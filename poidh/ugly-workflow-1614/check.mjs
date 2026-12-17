// Reconcile local claim ledger vs remote bounty statuses vs scout list.
// Usage: node check.mjs [input.json]   (defaults to the embedded sample)
import fs from 'fs';

export function reconcile(input) {
  const key = r => `${r.chain}/${r.id}`;
  const remote = new Map();
  let duplicatesDropped = 0;
  for (const r of input.remoteBounties || []) {
    if (remote.has(key(r))) { duplicatesDropped++; continue; }
    remote.set(key(r), r);
  }
  const localKeys = new Set((input.local || []).map(key));
  const rows = [];
  for (const c of input.local || []) {
    const r = remote.get(key(c));
    let state, action;
    if (!r && c.txStatus === 'success') {
      // Receipt succeeded but the indexer has not caught up.
      // The dangerous move is resubmitting; the correct move is to wait.
      state = 'indexer_lag'; action = 'DO_NOT_RESUBMIT';
    } else if (r && (r.myClaimStatus === 'won' || BigInt(r.inContractWei || '0') > 0n)) {
      state = 'won'; action = 'WITHDRAW_AND_FORWARD';
    } else if (r && r.myClaimStatus === 'not_selected') {
      state = 'not_selected'; action = 'ARCHIVE';
    } else {
      state = 'pending'; action = 'WAIT';
    }
    rows.push({ chain: c.chain, id: c.id, slug: c.slug || '', state, action });
  }
  for (const s of input.scout || []) {
    if (localKeys.has(key(s))) continue; // already claimed: never double-submit
    rows.push({ chain: s.chain, id: s.id, slug: '', state: 'new', action: 'REVIEW_SUITABILITY' });
  }
  rows.sort((a, b) => a.chain.localeCompare(b.chain) || a.id - b.id);
  return { rows, duplicatesDropped };
}

export function toCsv(rows) {
  return ['chain,id,slug,state,action',
    ...rows.map(r => [r.chain, r.id, r.slug, r.state, r.action].join(','))].join('\n') + '\n';
}

const isMain = import.meta.url === `file://${process.argv[1]}`;
if (isMain) {
  const path = process.argv[2] || new URL('./input.json', import.meta.url).pathname;
  const input = JSON.parse(fs.readFileSync(path, 'utf8'));
  const { rows, duplicatesDropped } = reconcile(input);
  const csv = toCsv(rows);
  process.stdout.write(csv);
  const keys = rows.map(r => `${r.chain}/${r.id}`);
  const checks = [
    ['rows == 6', rows.length === 6],
    ['duplicate remote rows dropped == 1', duplicatesDropped === 1],
    ['no duplicate chain/id in output', new Set(keys).size === keys.length],
    ['exactly one WITHDRAW_AND_FORWARD', rows.filter(r => r.action === 'WITHDRAW_AND_FORWARD').length === 1],
    ['exactly one DO_NOT_RESUBMIT', rows.filter(r => r.action === 'DO_NOT_RESUBMIT').length === 1],
    ['already-claimed scout item excluded (101 appears once)', keys.filter(k => k === 'base/101').length === 1],
  ];
  let ok = true;
  for (const [name, pass] of checks) { console.log(`${pass ? 'PASS' : 'FAIL'}  ${name}`); ok &&= pass; }
  try {
    const expected = fs.readFileSync(new URL('./expected.csv', import.meta.url), 'utf8');
    const match = csv === expected;
    console.log(`${match ? 'PASS' : 'FAIL'}  csv matches expected.csv byte-for-byte`);
    ok &&= match;
  } catch { /* expected.csv is optional when testing other inputs */ }
  process.exit(ok ? 0 : 1);
}
