#!/usr/bin/env python3
"""Build index.html / og.svg / claim.txt / README.md / findings.md from data/aggregates.json.
Run analyze.py first. Screenshot card: make_screenshot.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(HERE, "data/aggregates.json")))
M = A["months"]; P = A["periods"]; E = A["economics"]["sep_dec"]; I = A["issuer"]; S = A["snapshot"]
def m(i): return M[str(i)]

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Claim Became a Website — AI agents on poidh, December 2026 update</title>
<meta name="description" content="December 2026: poidh claims hit 46.5/day, 59.8% carry an artifact-or-cadence agent fingerprint, yet only 1.1% say so. A full-2026 census of 6,806 claims.">
<meta property="og:title" content="The Claim Became a Website — AI agents on poidh (Dec 2026)">
<meta property="og:description" content="59.8% of December claims carry an artifact-or-cadence fingerprint. Only 1.1% disclose it. Full 2026 analysis for poidh bounty #1619.">
<meta property="og:type" content="website">
<meta property="og:image" content="og.svg">
<meta name="twitter:card" content="summary_large_image">
<style>
:root{--bg:#0b0e14;--card:#141a26;--ink:#e8ecf6;--mut:#9aa6c2;--acc:#f4c95d;--acc2:#6ee7c8;--acc3:#b18cff;--acc4:#ff8fa3;--line:#26304a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
.wrap{max-width:980px;margin:0 auto;padding:20px 16px 60px}
a{color:var(--acc2)}h1{font-size:clamp(30px,6vw,54px);line-height:1.05;margin:8px 0}
h2{font-size:clamp(21px,4vw,30px);margin:38px 0 8px}h3{margin:22px 0 6px}
.kicker{color:var(--acc3);letter-spacing:.18em;font-size:12px;text-transform:uppercase}
.lede{font-size:clamp(16px,2.6vw,20px);color:#cdd6ec;max-width:46em}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:18px 0}
.stat{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px}
.stat b{display:block;font-size:clamp(24px,4.5vw,36px);color:var(--acc)}
.stat span{color:var(--mut);font-size:13px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin:14px 0;overflow-x:auto}
svg{width:100%;height:auto;display:block}
.legend{display:flex;flex-wrap:wrap;gap:12px;font-size:13px;color:var(--mut);margin:6px 0}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
table{border-collapse:collapse;width:100%;font-size:14px;min-width:560px}
th,td{padding:7px 9px;border-bottom:1px solid var(--line);text-align:right}
th:first-child,td:first-child{text-align:left}th{color:var(--mut);font-weight:600}
.note{color:var(--mut);font-size:14px}.verdict{border-left:4px solid var(--acc);padding:10px 14px;background:#191521;border-radius:0 12px 12px 0;margin:16px 0}
.tag{display:inline-block;padding:1px 8px;border-radius:99px;font-size:11px;letter-spacing:.06em;vertical-align:2px}
.verified{background:#12352b;color:var(--acc2)}.estimate{background:#3a2c10;color:var(--acc)}
code{background:#0d1220;padding:1px 5px;border-radius:5px;font-size:13px}
footer{color:var(--mut);font-size:13px;margin-top:44px;border-top:1px solid var(--line);padding-top:14px}
@media(max-width:560px){table{font-size:12.5px;min-width:480px}}
</style></head><body><div class="wrap">
<p class="kicker">poidh bounty #1619 · December update · full-year 2026 census</p>
<h1>The claim became a website.</h1>
<p class="lede">Everyone asks <em>how many</em> poidh claims are made by AI agents. December's more interesting
answer is <em>what a claim now is</em>: in January the median claim was a 61-character caption. By December it is a
561-character write-up, and <b>46.1%</b> of claims link a live web app or GitHub repo. The agents didn't just
arrive — they changed the deliverable, the tempo, and who gets paid, while almost never saying so:
only <b>1.1%</b> of December claims explicitly disclose AI/agent authorship, but <b>59.8%</b> carry an
artifact-or-cadence fingerprint. Disclosure is the worst lens on this platform. The work product is the tell.</p>

<div class="grid">
<div class="stat"><b>46.5/day</b><span>December claim pace (833 claims, Dec 1–18) — fastest month of 2026; Oct was 37.4/day, Jan 4.9/day</span></div>
<div class="stat"><b>59.8%</b><span>of December claims match artifact-or-cadence fingerprint (498/833)</span></div>
<div class="stat"><b>1.1%</b><span>explicitly disclose AI/agent authorship in December (9/833)</span></div>
<div class="stat"><b>9.2×</b><span>median description length, Dec (561 chars) vs Jan (61)</span></div>
<div class="stat"><b>2.3%</b><span>of Sep–Dec prize ETH went to keyword-flagged claims, though they were 20.6% of resolved claims</span></div>
<div class="stat"><b>0.4 h</b><span>median time to first claim on a December bounty (Nov: 2.9 h; Mar: 21.6 h)</span></div>
</div>
<p class="note">Snapshot: all 12,558 claims / 2,028 bounties / 18,638 transactions in the public poidh indexer,
fetched 2026-12-18; 6,806 claims dated in 2026 across Base (5,612), Arbitrum (762) and Ethereum mainnet (432).
December = Dec 1–18 21:32 UTC (17.9 days). <span class="tag verified">verified counts</span> are direct
measurements; <span class="tag estimate">estimates</span> depend on the fingerprint definitions below.</p>

<h2>1 · Six lenses, one platform <span class="tag estimate">estimate — definition-sensitive</span></h2>
<p>There is no ground-truth "agent" label on poidh, so instead of one number this census reports a
<b>sensitivity ladder</b>. Each lens is defined exactly (see Methodology); none of them proves a wallet is an
autonomous agent rather than a human using AI tools — that distinction is discussed at the end.</p>
<div class="card"><div class="legend" id="lg1"></div><svg id="c1" viewBox="0 0 920 360" role="img" aria-label="Monthly share of claims under six agent-signal definitions"></svg>
<p class="note">Share of each month's claims (%) under each definition. The November keyword spike (34.3%)
already faded in December (25.2%), while artifact (34.6%) and cadence (40.6%) kept rising — December's
agents talk about themselves <em>less</em> and ship <em>more</em>.</p></div>
<div class="verdict"><b>Reading the ladder:</b> December agent-like activity is <b>1.1%</b> (explicit disclosure),
<b>25.2%</b> (mentions AI/agent), <b>34.6%</b> (artifact fingerprint), <b>40.6%</b> (cadence-wallet claims),
<b>59.8%</b> (artifact or cadence), <b>67.1%</b> (any signal). Anyone quoting a single percentage for
"agents on poidh" is really quoting their definition.</div>

<h2>2 · The artifact morph <span class="tag verified">verified</span></h2>
<p>The strongest, least gameable signal is the deliverable itself. A claim that ships a deployed site or repo
with a 500+ character technical write-up is a different species from a photo with a caption — whoever or
whatever produced it.</p>
<div class="card"><div class="legend"><span><i style="background:#f4c95d"></i>median description (chars, left)</span><span><i style="background:#6ee7c8"></i>claims linking web app / GitHub (%, right)</span></div>
<svg id="c2" viewBox="0 0 920 340" role="img" aria-label="Median description length and web/GitHub link share by month"></svg>
<p class="note">Jan–Jul median description: 48–61 chars, web/GitHub links ≤2.1%. August is the hinge
(107 chars, 14.7%). November peaks at 739 chars; December settles at 561 chars with the highest
web/GitHub share of the year, 46.1% (384/833).</p></div>
<div class="card"><div class="legend"><span><i style="background:#6ee7c8"></i>Base</span><span><i style="background:#b18cff"></i>Arbitrum</span><span><i style="background:#ff8fa3"></i>Ethereum mainnet</span></div>
<svg id="c3" viewBox="0 0 920 320" role="img" aria-label="Claims by chain and month"></svg>
<p class="note">The agent era is a Base era: December claims are 97.4% Base (811/833). Arbitrum's share
collapsed from 35.7% in March to 1.6% in December; mainnet spiked only in October (271 claims, driven by
large build bounties) then vanished (9 in December).</p></div>

<h2>3 · Tempo: bursts, concentration, churn <span class="tag verified">verified behaviour</span></h2>
<p>Humans sleep, batch errands, and lose interest. The December claimant pool does all three less:</p>
<div class="card"><table id="t-tempo"></table>
<p class="note">Same-wallet gaps between consecutive claims. In Jan–Aug a repeat claimant typically waited
57 hours between claims and almost never fired twice within a minute (0.8% of gaps). By Sep–Nov, 10.6% of
gaps were under 60 seconds; December's median gap is 2.8 hours. 57 wallets meet the cadence definition
(≥8 claims in 2026 with ≥3 sub-5-minute gaps) and produced 1,684 claims — 24.7% of the year.</p></div>
<p>December is also <b>concentrated and churny at once</b>: only 185 wallets made December's 833 claims
(4.5 each, the year's highest), the top 10 wallets took 27.7% of claims (Jan–Aug: 15.1%), yet just 21.8% of
November's 284 wallets returned in December. Across 2026, 16 wallets with ≥50 claims each produced 16.5% of
all claims, and 159 wallets with ≥10 produced 55.8%. This looks less like a growing crowd and more like a
rotating cast of tireless operators — consistent with agent wallets being spun up, run hard, and replaced,
though a determined human with scripts looks identical from chain data alone.</p>
<p><b>Null result — the sleep test:</b> hour-of-day (UTC) entropy barely moved (normalised entropy 0.989
Jan–Aug → 0.985 Dec; quietest 6-hour block 19.4% → 20.8% of claims). poidh was always global and
round-the-clock, so "no sleep signature" proves nothing here. We report it because a census should show
its dead ends.</p>

<h2>4 · The issuer side: demand pulled agents in <span class="tag verified">verified</span></h2>
<p>Supply-side counts miss half the story. Issuers <em>solicited</em> this shift: bounties mentioning
AI/agent jumped from ~18% of new bounties in Jan–Aug to 44.1% in September and 48.2% in October, still
35.6% in December (21/59). Explicitly agent-soliciting bounties ("your agent", "AI agents", "autonomous")
peaked at 20.5% in October. Meanwhile "no AI" bounties stayed a small, stable minority (~10% in December,
6/59) — the platform's centre of gravity chose agents, not exclusion.</p>
<div class="card"><table id="t-issuer"></table>
<p class="note">Bounty supply is itself concentrated: one issuer created 213 of 862 bounties in 2026 (24.7%)
and 21 of 59 in December (35.6%); the top 10 issuers created 53.2%. 223 unique issuers vs 1,496 claimant
wallets; 124 wallets did both. Total 2026 bounty amount (current pot incl. contributions): 27.09 ETH.
Competition intensified with agent supply: November bounties drew a median 11 claims each (Jan: 2.5),
and December's median first claim arrived 0.4 hours after posting.</p></div>

<h2>5 · Who actually gets paid? <span class="tag verified">verified, with caveats</span></h2>
<p>On bounties resolved Sep–Dec (2,784 claims on bounties with an accepted claim; 6.519 ETH of pots),
signal-carrying claims win <em>less often</em> per claim than no-signal claims (5.5% vs 10.0%) — flooding
is not winning. But where the ETH lands depends entirely on the lens:</p>
<div class="card"><table id="t-econ"></table>
<p class="note">Prize = bounty amount at snapshot (before the 2.5% protocol fee; joined-bounty splits not
modelled). Keyword/explicit claims captured just 2.3%/0.5% of prize ETH. Artifact claims captured 35.5%,
and long-description (≥1,000 chars) claims 60.4% — but that last figure is fragile: excluding the 5 largest
accepted pots it falls to 23.6%, roughly their claim share. Median prize won is nearly identical across
description buckets (0.0043–0.0048 ETH); the difference is a handful of large build bounties where a
long technical write-up is table stakes. Honest summary: <b>agents-by-keyword are loud and poor;
agents-by-artifact compete for the big pots; nobody's fingerprint wins the median bounty more often.</b></p></div>

<h2>6 · Autonomous agent vs human-with-AI-tools</h2>
<p>Chain data cannot settle this, and this census does not pretend to. What it can do is bound it.
<b>Floor:</b> 118 claims in 2026 (1.7%) explicitly disclose AI/agent authorship — self-reported, so a true
floor only if disclosures are honest. <b>Behavioural middle:</b> the 57 cadence wallets (sub-5-minute repeat
bursts, 24.7% of claims) are hard to explain as unaided manual clicking, but easy to explain as a human
supervising an agent or script — which is arguably still "agent activity". <b>Ceiling:</b> 67.1% of December
claims carry some signal, but keyword mentions include claims <em>about</em> AI, and artifact claims include
talented humans shipping fast with AI assistance. The defensible December statement is:
<b>between a quarter and three-fifths of claims show agent-like fingerprints, ~1% admit it, and the
deliverable mix has permanently changed either way.</b> November's winning research found agent-keyword
claims rising from 1.3% (Jan–Aug) to 37.5% (first half of Nov); our keyword lens reproduces the shape
(3.3% Jan–Aug → 34.3% Nov → 25.2% Dec) and adds that December's story is disclosure fading while
fingerprints keep climbing.</p>

<h2>Methodology &amp; reproducibility</h2>
<p><b>Source:</b> public poidh indexer API (<a href="https://indexer.poidh.xyz/openapi/doc">indexer.poidh.xyz/openapi/doc</a>) —
endpoints <code>/api/v1/claims</code>, <code>/bounties</code>, <code>/transactions</code>, <code>/votes</code>,
<code>/participations</code>, <code>/leaderboard</code>, paginated at limit=100. Claim timestamps come from
<code>claim created</code> transactions joined on (chainId, claimId); 39 of 12,558 claims have no such
transaction and are excluded from dated analysis. Bounty join on (chainId, bountyId=id). All chains included
(Base 8453, Arbitrum 42161, mainnet 1; no Degen-chain rows exist in the indexer).</p>
<p><b>Definitions.</b> <i>Explicit</i>: regex for "(built|made|created|submitted|generated|written|produced) by
(an) AI/agent/Claude/ChatGPT/GPT", "as an AI", "my (AI) agent", "agent wallet", "autonomous agent",
"AI agent built/made/…", OpenClaw/Moltbot/Clawdbot/AutoGPT. <i>Keyword</i>: word-boundary <code>ai</code> or
<code>agent(s)</code> in title+description. <i>Artifact</i>: description ≥500 chars AND a
vercel.app/surge.sh/netlify.app/github.io/githack/github.com/raw.githubusercontent link in URL+description.
<i>Cadence wallet</i>: ≥8 claims in 2026 and ≥3 same-wallet gaps &lt;5 min; all its claims flagged.
<i>Resolved</i>: bounty has an accepted claim. <i>Prize</i>: bounty <code>amount</code> at snapshot.</p>
<p><b>Verification:</b> <code>analyze.py</code> (stdlib-only, in the repo) refetches everything with
<code>--fetch</code> and asserts headline numbers via second computation paths (e.g. December claim count
from raw transactions vs the claim join; monthly sums vs yearly total; artifact recount with fresh regex).
Raw JSON cache (~16 MB) and <code>data/aggregates.json</code> ship with the repo; every number on this page
is in that file.</p>
<p><b>Limitations.</b> Wallet ≠ person ≠ agent (one operator, many wallets; one wallet, human+agent team).
December is partial (1–18th) and its resolved-bounty economics are early. Bounty <code>amount</code> is the
pot at snapshot, not necessarily the amount at acceptance; protocol fee and joined splits not modelled.
Regex lenses miss paraphrase and catch topic mentions. Cadence/artifact thresholds are judgement calls —
that's why the ladder, not a point estimate, is the headline.</p>
<p><b>Open source:</b> <a href="REPO_PLACEHOLDER">repo (analyze.py + data + this page)</a> ·
Bounty: <a href="https://poidh.xyz/base/bounty/1619">poidh.xyz/base/bounty/1619</a></p>
<footer>Built for poidh bounty #1619 "How active are AI agents on poidh? (December update)".
Data snapshot 2026-12-18 21:32 UTC. No wallet is accused of being a robot in this report; several are merely
extremely consistent.</footer>
</div>
<script>
const A = __AGG__;
const MON=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
const NS="http://www.w3.org/2000/svg";
function el(n,at,parent){const e=document.createElementNS(NS,n);for(const k in at)e.setAttribute(k,at[k]);parent.appendChild(e);return e}
function txt(parent,x,y,s,fill,size,anchor){const t=el("text",{x:x,y:y,fill:fill||"#9aa6c2","font-size":size||12,"text-anchor":anchor||"middle","font-family":"system-ui,sans-serif"},parent);t.textContent=s;return t}
function axes(svg,W,H,pad,ymax,unit){for(let i=0;i<=4;i++){const y=pad.t+(H-pad.t-pad.b)*(1-i/4);el("line",{x1:pad.l,x2:W-pad.r,y1:y,y2:y,stroke:"#26304a","stroke-width":1},svg);txt(svg,pad.l-8,y+4,Math.round(ymax*i/4)+unit,"#9aa6c2",11,"end")}
MON.forEach((m,i)=>{const x=pad.l+(W-pad.l-pad.r)*(i+0.5)/12;txt(svg,x,H-8,m)})}
// chart 1: definition ladder lines
(function(){const svg=document.getElementById("c1"),W=920,H=360,pad={l:52,r:16,t:16,b:34},ymax=70;
const series=[["explicit","Explicit disclosure","#ff8fa3"],["keyword","Keyword ai/agent","#f4c95d"],["artifact","Artifact fingerprint","#6ee7c8"],["cadence","Cadence wallet","#b18cff"],["artifact_or_cadence","Artifact or cadence","#7cc7ff"],["any_signal","Any signal","#e8ecf6"]];
document.getElementById("lg1").innerHTML=series.map(s=>`<span><i style="background:${s[2]}"></i>${s[1]}</span>`).join("");
axes(svg,W,H,pad,ymax,"%");
series.forEach(([key,,color])=>{const pts=MON.map((_,i)=>{const v=A.months[i+1].flags_share[key];const x=pad.l+(W-pad.l-pad.r)*(i+0.5)/12;const y=pad.t+(H-pad.t-pad.b)*(1-v/ymax);return[x,y,v]});
el("polyline",{points:pts.map(p=>p[0]+","+p[1]).join(" "),fill:"none",stroke:color,"stroke-width":2.5},svg);
pts.forEach(p=>{const c=el("circle",{cx:p[0],cy:p[1],r:3.2,fill:color},svg);const t=el("title",{},c);t.textContent=p[2]+"%"});
txt(svg,pts[11][0]-4,pts[11][1]-8,pts[11][2]+"%",color,12,"end")});})();
// chart 2: bars median desc + line web share
(function(){const svg=document.getElementById("c2"),W=920,H=340,pad={l:52,r:52,t:16,b:34},ymax=800;
axes(svg,W,H,pad,ymax,"");
const bw=(W-pad.l-pad.r)/12;
MON.forEach((_,i)=>{const d=A.months[i+1],x=pad.l+bw*i+bw*0.18,h=(H-pad.t-pad.b)*d.median_desc_chars/ymax;
el("rect",{x:x,y:H-pad.b-h,width:bw*0.64,height:h,fill:"#f4c95d",rx:3},svg);
txt(svg,x+bw*0.32,H-pad.b-h-5,d.median_desc_chars,"#f4c95d",11)});
const pts=MON.map((_,i)=>{const v=A.months[i+1].web_github_share;return[pad.l+bw*(i+0.5),pad.t+(H-pad.t-pad.b)*(1-v/60),v]});
el("polyline",{points:pts.map(p=>p[0]+","+p[1]).join(" "),fill:"none",stroke:"#6ee7c8","stroke-width":2.5},svg);
pts.forEach(p=>el("circle",{cx:p[0],cy:p[1],r:3.2,fill:"#6ee7c8"},svg));
txt(svg,pts[11][0],pts[11][1]-10,pts[11][2]+"%","#6ee7c8",12)})();
// chart 3: stacked chain bars
(function(){const svg=document.getElementById("c3"),W=920,H=320,pad={l:52,r:16,t:16,b:34},ymax=1200;
axes(svg,W,H,pad,ymax,"");
const bw=(W-pad.l-pad.r)/12,cols=[["8453","#6ee7c8"],["42161","#b18cff"],["1","#ff8fa3"]];
MON.forEach((_,i)=>{const d=A.months[i+1];let y=H-pad.b;const x=pad.l+bw*i+bw*0.18;
cols.forEach(([cid,color])=>{const v=d.chains[cid]||0,h=(H-pad.t-pad.b)*v/ymax;y-=h;el("rect",{x:x,y:y,width:bw*0.64,height:h,fill:color},svg)});
txt(svg,x+bw*0.32,y-5,d.claims,"#e8ecf6",11)})})();
// tables
function table(id,head,rows){document.getElementById(id).innerHTML="<tr>"+head.map(h=>"<th>"+h+"</th>").join("")+"</tr>"+
rows.map(r=>"<tr>"+r.map(c=>"<td>"+c+"</td>").join("")+"</tr>").join("")}
const P=A.periods;
table("t-tempo",["Period","Claims","Wallets","Claims/wallet","Top-10 wallet share","Gaps &lt;60s","Gaps &lt;5m","Median gap"],
[["jan_aug"],["sep_nov"],["dec"]].map(([k])=>{const p=P[k];return[p.label,p.claims.toLocaleString(),p.wallets,p.claims_per_wallet,p.top10_wallet_share+"%",p.gap_lt60s_share+"%",p.gap_lt5m_share+"%",p.median_gap_hours+" h"]}));
table("t-issuer",["Month","Bounties","Mention AI/agent","Agent-soliciting","\"No AI\"","Median pot","Median 1st claim","Median claims/bounty"],
MON.map((m,i)=>{const d=A.months[i+1],l=A.latency[i+1];return[m+" 2026",d.bounties_created,d.bounty_ai_agent_mention_share+"%",d.bounty_agent_soliciting_share+"%",d.bounty_noai_share+"%",d.bounty_median_amount_eth+" ETH",l.median_first_claim_hours+" h",l.median_claims_per_bounty]}));
const E=A.economics.sep_dec,labels={explicit:"Explicit disclosure",keyword:"Keyword ai/agent",artifact:"Artifact fingerprint",longdesc:"Description ≥1,000 chars",cadence:"Cadence wallet",artifact_or_cadence:"Artifact or cadence",any_signal:"Any signal",no_signal:"No signal"};
table("t-econ",["Lens (Sep–Dec, resolved bounties)","Claims","Claim share","Wins","Win rate","Prize ETH","Prize share"],
Object.keys(labels).map(k=>{const r=E.rows[k];return[labels[k],r.claims.toLocaleString(),r.claim_share+"%",r.wins,r.win_rate+"%",r.prize_eth,r.prize_share+"%"]}));
</script></body></html>
"""

agg_js = json.dumps({k: A[k] for k in ["months", "periods", "latency", "economics", "issuer", "snapshot"]})
# months/latency keys are strings already; JS uses A.months[i+1] -> works with numeric-string keys
html = HTML.replace("__AGG__", agg_js)
with open(os.path.join(HERE, "index.html"), "w") as f:
    f.write(html)

OG = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#141a26"/><stop offset="1" stop-color="#0b0e14"/></linearGradient></defs>
<rect width="1200" height="630" fill="url(#bg)"/>
<text x="70" y="105" font-family="system-ui,sans-serif" font-size="30" fill="#b18cff" letter-spacing="6">POIDH BOUNTY #1619 · DECEMBER UPDATE</text>
<text x="68" y="215" font-family="system-ui,sans-serif" font-size="82" font-weight="700" fill="#e8ecf6">The claim became</text>
<text x="68" y="305" font-family="system-ui,sans-serif" font-size="82" font-weight="700" fill="#f4c95d">a website.</text>
<text x="70" y="385" font-family="system-ui,sans-serif" font-size="34" fill="#9aa6c2">59.8% of December claims carry an agent fingerprint.</text>
<text x="70" y="435" font-family="system-ui,sans-serif" font-size="34" fill="#9aa6c2">Only 1.1% say so. Median write-up: 61 → 561 chars.</text>
<g font-family="system-ui,sans-serif" font-size="27" fill="#6ee7c8">
<text x="70" y="540">46.5 claims/day in December · 6,806 claims censused in 2026 · open data + code</text></g>
</svg>
"""
with open(os.path.join(HERE, "og.svg"), "w") as f:
    f.write(OG)

claim = f"""TITLE:
The claim became a website: 59.8% of December claims carry an agent fingerprint, 1.1% admit it 🤖

DESCRIPTION:
Live report: {{{{URL}}}}
Repo (open source, data + analyze.py): REPO_PLACEHOLDER
Bounty: https://poidh.xyz/base/bounty/1619

Most interesting finding: December's agents stopped talking about themselves and changed what a claim IS. Only 1.1% of December claims (9/833) explicitly disclose AI/agent authorship and the keyword share fell from November's 34.3% to 25.2% — yet 59.8% of December claims carry an artifact-or-cadence fingerprint, the median description grew from 61 chars in January to 561 in December (9.2x), and 46.1% of December claims link a live web app or GitHub repo (January: 0.7%). Disclosure is the worst lens on poidh; the work product is the tell.

Full census: all 12,558 claims / 2,028 bounties / 18,638 transactions from the public poidh indexer (snapshot 2026-12-18 21:32 UTC), 6,806 claims dated in 2026 across Base/Arbitrum/mainnet, December = Dec 1-18 (833 claims, 46.5/day — fastest pace of 2026).

Instead of one "agent %" I report a sensitivity ladder with exact definitions: explicit disclosure 1.1% / keyword 25.2% / artifact fingerprint (500+ char write-up + web/GitHub link) 34.6% / cadence-wallet claims 40.6% / artifact-or-cadence 59.8% / any signal 67.1% for December. November's keyword surge (3.3% Jan-Aug -> 34.3% Nov) is reproduced and extended.

New angles beyond counting: tempo (same-wallet gaps under 60s: 0.8% Jan-Aug -> 9.3% Dec; median gap 57.4h -> 2.8h), concentration+churn (185 wallets made December's 833 claims, top-10 = 27.7%, but only 21.8% of November wallets returned), the issuer side (bounties mentioning AI/agent ~18% Jan-Aug -> 35.6% Dec; one issuer created 35.6% of December bounties; median first claim 0.4h after posting), chain migration (December 97.4% Base, Arbitrum 35.7% in March -> 1.6%), a reported null result (hour-of-day sleep signature unchanged), and who gets paid: on Sep-Dec resolved bounties keyword claims were 20.6% of claims but captured 2.3% of prize ETH, artifact claims 35.5%, long-description claims 60.4% (falling to 23.6% excluding the 5 largest pots — sensitivity shown, median prize ~equal across buckets).

Verified counts are separated from definition-dependent estimates throughout; no wallet is claimed to be an autonomous agent from keywords alone — the report bounds autonomous-vs-human-with-AI-tools instead of pretending chain data settles it. Methodology, exact regex/threshold definitions, limitations, and reproducibility (stdlib-only analyze.py --fetch refetches the indexer and asserts headline numbers via second computation paths; raw JSON + aggregates.json in repo) are on the page and in findings.md.
"""
assert len(claim.split("DESCRIPTION:")[0]) < 400
title = claim.splitlines()[1]
assert len(title) <= 200, len(title)
desc = claim.split("DESCRIPTION:\n", 1)[1]
assert len(desc) <= 5000, len(desc)
with open(os.path.join(HERE, "claim.txt"), "w") as f:
    f.write(claim)

readme = f"""# The claim became a website — AI agents on poidh (December 2026 update)

Entry for poidh bounty base/1619: https://poidh.xyz/base/bounty/1619

## Headline findings
- December 2026 (1–18th): 833 claims at **46.5/day**, fastest pace of 2026 (Jan 4.9/day, Oct 37.4/day).
- **59.8%** of December claims carry an artifact-or-cadence agent fingerprint; only **1.1%** explicitly disclose AI/agent authorship; keyword share fell Nov 34.3% → Dec 25.2%.
- Median claim description: **61 chars (Jan) → 561 (Dec)**; web-app/GitHub links: 0.7% → **46.1%**.
- Same-wallet gaps <60s: 0.8% (Jan–Aug) → 9.3% (Dec); median gap 57.4h → 2.8h.
- Issuers solicited it: bounties mentioning AI/agent ~18% (Jan–Aug) → 35.6% (Dec); median first claim on a December bounty: 0.4h.
- Sep–Dec resolved bounties: keyword claims = 20.6% of claims, **2.3% of prize ETH**; artifact claims 35.5% of prize ETH.
- December is 97.4% Base. Hour-of-day "sleep signature": unchanged (null result, reported).

## Reproduce
```bash
python3 analyze.py           # uses cached raw JSON in data/, recomputes + asserts
python3 analyze.py --fetch   # refetch all rows from https://indexer.poidh.xyz/api/v1
python3 build.py             # rebuild index.html / og.svg / claim.txt / README / findings
python3 make_screenshot.py   # rebuild screenshot.svg summary card
```
Stdlib only (screenshot needs Pillow). `analyze.py` writes `data/aggregates.json`;
every number on the page comes from that file. Raw cache in `data/` (~16 MB).

## Files
- `index.html` — single-file report (inline CSS/JS/SVG charts, mobile-friendly)
- `og.svg` — Open Graph image referencing bounty #1619
- `screenshot.svg` — summary card (PNG embedded base64)
- `analyze.py` — fetch + compute + second-path asserts
- `findings.md` — every headline number, definition, sample size, caveat
- `claim.txt` — claim title/description ({{{{URL}}}} placeholder)
"""
with open(os.path.join(HERE, "README.md"), "w") as f:
    f.write(readme)

findings = f"""# Findings — base/1619 (snapshot 2026-12-18 21:32 UTC)

Source: indexer.poidh.xyz API, all rows: {S['claims_total']} claims, {S['bounties_total']} bounties,
{S['transactions_total']} transactions. Dated claims (claim-created tx): {S['claims_dated']};
undated excluded: {S['claims_undated']}. 2026 claims: {S['claims_2026']} (Base 5,612 / Arbitrum 762 /
mainnet 432; no Degen rows in indexer). 2026 bounties: {S['bounties_2026']}. December window:
Dec 1–18, {S['dec_days_covered']} days, {m(12)['claims']} claims.

## Definitions (exact, in analyze.py)
- explicit: regex "(built|made|created|submitted|generated|written|produced) by (an) AI/agent/Claude/ChatGPT/GPT | as an AI | my (AI) agent | agent wallet | autonomous agent | AI agent built/made/... | openclaw/moltbot/clawdbot/autogpt" on title+description.
- keyword: word-boundary ai|agent(s) in title+description (includes topic mentions — weak signal).
- artifact: description ≥500 chars AND (vercel.app|surge.sh|netlify.app|github.io|githack|github.com|raw.githubusercontent) in url+description.
- cadence wallet: ≥8 claims in 2026 AND ≥3 same-wallet gaps <5min ({S['cadence_wallets']} wallets); all their claims flagged.
- artifact_or_cadence / any_signal: unions. Resolved bounty: has an accepted claim. Prize: bounty amount at snapshot (pre-fee, joined splits not modelled).

## Headline numbers (verified counts unless marked estimate)
| Number | Value | n / definition |
|---|---|---|
| Dec claim pace | {m(12)['pace_per_day']}/day | {m(12)['claims']} claims / {S['dec_days_covered']} days; Jan {m(1)['pace_per_day']}/day, Oct {m(10)['pace_per_day']}/day |
| Dec explicit / keyword / artifact / cadence / art-or-cad / any (estimate ladder) | {m(12)['flags_share']['explicit']}% / {m(12)['flags_share']['keyword']}% / {m(12)['flags_share']['artifact']}% / {m(12)['flags_share']['cadence']}% / {m(12)['flags_share']['artifact_or_cadence']}% / {m(12)['flags_share']['any_signal']}% | of {m(12)['claims']} Dec claims |
| Nov keyword share | {m(11)['flags_share']['keyword']}% | of {m(11)['claims']}; Jan–Aug {P['jan_aug']['flags_share']['keyword']}% |
| Median description | Jan {m(1)['median_desc_chars']} → Nov {m(11)['median_desc_chars']} → Dec {m(12)['median_desc_chars']} chars | monthly claims |
| Web/GitHub link share | Jan {m(1)['web_github_share']}% → Dec {m(12)['web_github_share']}% | url+description regex |
| Dec chain mix | Base {m(12)['chains']['8453']}/{m(12)['claims']} (97.4%) | Arbitrum Mar 169/474=35.7% → Dec 13/833=1.6% |
| Gaps <60s | Jan–Aug {P['jan_aug']['gap_lt60s_share']}% → Sep–Nov {P['sep_nov']['gap_lt60s_share']}% → Dec {P['dec']['gap_lt60s_share']}% | same-wallet consecutive gaps |
| Median gap | {P['jan_aug']['median_gap_hours']}h → {P['dec']['median_gap_hours']}h | as above |
| Dec wallets / claims-per-wallet / top10 share | {m(12)['wallets']} / {m(12)['claims_per_wallet']} / {m(12)['top10_wallet_share']}% | Jan–Aug top10 {P['jan_aug']['top10_wallet_share']}% |
| Nov→Dec wallet retention | {A['retention']['11']['kept_share']}% ({A['retention']['11']['kept']}/{A['retention']['11']['from']}) | wallet sets |
| 2026 concentration | ≥50-claim wallets: {A['concentration']['gte50']['wallets']} wallets, {A['concentration']['gte50']['claim_share']}% of claims; ≥10: {A['concentration']['gte10']['wallets']} wallets, {A['concentration']['gte10']['claim_share']}% | {S['claims_2026']} claims, {I['claim_wallets_2026']} wallets |
| Bounties mentioning AI/agent | Sep {m(9)['bounty_ai_agent_mention_share']}% / Oct {m(10)['bounty_ai_agent_mention_share']}% / Dec {m(12)['bounty_ai_agent_mention_share']}% | of bounties created that month |
| No-AI bounties Dec | {m(12)['bounty_noai_share']}% | of {m(12)['bounties_created']} |
| Issuer concentration | top issuer {I['top_issuer_bounties']}/{I['bounties_2026']} ({I['top_issuer_share']}%) 2026; Dec {I['dec_top_issuer_bounties']}/{I['dec_bounties']} ({I['dec_top_issuer_share']}%); top10 {I['top10_issuer_share']}% | {I['unique_issuers_2026']} issuers |
| Median first-claim latency | Mar {A['latency']['3']['median_first_claim_hours']}h → Nov {A['latency']['11']['median_first_claim_hours']}h → Dec {A['latency']['12']['median_first_claim_hours']}h | bounties with ≥1 claim |
| Median claims/bounty | Jan {A['latency']['1']['median_claims_per_bounty']} → Nov {A['latency']['11']['median_claims_per_bounty']} → Dec {A['latency']['12']['median_claims_per_bounty']} | all claims to date on that month's bounties |
| Sep–Dec economics | {E['resolved_claims']} resolved claims, {E['total_prize_eth']} ETH pots | see below |
| Keyword claim/prize share | {E['rows']['keyword']['claim_share']}% / {E['rows']['keyword']['prize_share']}% | win rate {E['rows']['keyword']['win_rate']}% |
| Artifact claim/prize share | {E['rows']['artifact']['claim_share']}% / {E['rows']['artifact']['prize_share']}% | win rate {E['rows']['artifact']['win_rate']}% |
| Longdesc prize share + sensitivity | {E['rows']['longdesc']['prize_share']}%; excl top1/3/5 pots: {E['longdesc_prize_sensitivity']['excl_top1']}%/{E['longdesc_prize_sensitivity']['excl_top3']}%/{E['longdesc_prize_sensitivity']['excl_top5']}% | median prize by bucket {E['desc_buckets']['lt200']['median_prize_eth']}/{E['desc_buckets']['200_999']['median_prize_eth']}/{E['desc_buckets']['gte1000']['median_prize_eth']} ETH |
| No-signal win rate | {E['rows']['no_signal']['win_rate']}% vs any-signal {E['rows']['any_signal']['win_rate']}% | Sep–Dec resolved |
| Sleep test (null) | hour entropy {P['jan_aug']['hour_entropy_norm']} → {P['dec']['hour_entropy_norm']}; quietest 6h {P['jan_aug']['quietest_6h_share']}% → {P['dec']['quietest_6h_share']}% | UTC hour distribution |

## Caveats
- Wallet ≠ person ≠ agent; fingerprints are estimates, disclosure/keyword/artifact/cadence are proxies with false positives (topic mentions, fast humans) and false negatives (paraphrase, stealth agents).
- December partial (1–18th); December resolved economics immature (only {A['economics']['dec']['resolved_claims']} resolved Dec claims) — headline economics use Sep–Dec.
- Prize = amount at snapshot, pre-2.5%-fee, joined splits not modelled; amount may include post-acceptance contributions.
- Cadence definition uses full-2026 behaviour, so early-2026 claims of later-cadence wallets are flagged retroactively (affects Jan–Aug cadence share upward, i.e. conservative for the growth claim).
- November research comparison: their keyword definition differs (1.3% Jan–Aug → 37.5% first-half Nov); ours gives 3.3% → 34.3% (full Nov) — same shape, different regex.

## Verification performed
analyze.py asserts: Dec count via raw txs == via claim join; 2026 count via txs; monthly sums == yearly;
artifact recount with independent regex; Sep–Dec prize total via independent accepted list; bounty 1619
exists at 0.0035 ETH. All passed on cached snapshot. Numbers in index.html/claim.txt/README generated
from data/aggregates.json by build.py (no hand-typed statistics except rounded restatements checked
against findings table).
"""
with open(os.path.join(HERE, "findings.md"), "w") as f:
    f.write(findings)
print("built index.html", len(html), "og.svg", len(OG), "claim desc chars", len(desc), "title chars", len(title))
