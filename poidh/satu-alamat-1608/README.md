# Satu Alamat — poidh for smart wallets, one address end to end

Entry for [poidh bounty #1608](https://poidh.xyz/base/bounty/1608) ("Build a smart wallet-friendly poidh frontend").
Live app: https://raw.githack.com/ahmadkhoiri271092-netizen/bounty/main/poidh/satu-alamat-1608/index.html
OG image: `og.svg` (references bounty #1608) · Safe App manifest: `manifest.json`

"Satu alamat" is Indonesian for "one address": the smart account, the bounty
issuer, and the winning NFT's home are the same address.

## The problem, verified

poidh V3 rejects contract issuers: `ContractsCannotCreateBounties()`
(selector `0x4b087ad8`). Verified three ways against live Base:

1. poidh's own MCP `prepare_create_bounty`, simulated from a real Safe proxy,
   refuses: *"is a smart-contract wallet. poidh only lets regular wallets
   (EOAs) create bounties, so this transaction would fail."*
2. The official ABI (`picsoritdidnthappen/poidh-app`, staging,
   `src/constant/abi/abi.ts`) contains that error.
3. `eth_call` simulation of `createOpenBounty` from an EOA succeeds; note
   `eth_call` sets `origin = sender`, so it cannot reproduce the
   contract-wallet revert — which is why this app classifies bytecode
   *before* asking for a signature.

## Architecture

Zero backend, zero custody, no intermediary accounts, no new contracts.
One static HTML file. It talks only to: an IPFS gateway (draft read —
poidh's draft `/data` sends no CORS header, the gateway does; verified),
poidh's public bounty `/data` (CORS `*`; verified), public RPCs, and the
user's wallet.

1. **Draft** — paste `poidh.xyz/d/<cid>`; the CID is resolved from IPFS,
   falling back to poidh `/data`, then to pasted JSON. Amount and solo/open
   stay editable; the draft creator is shown so you know *you* become issuer.
2. **Classify** — `eth_getCode` on the connected account:
   - `0xef0100…` (23 bytes) → **EIP-7702 delegated smart account**: issues
     directly; NFT is minted to this address.
   - empty → **plain EOA**: works today; upgrading the same address in the
     wallet adds batching/passkeys without changing the issuer.
   - anything else → **Safe / ERC-4337 contract wallet**: creation would
     revert, so the app refuses to send it and offers the batch export.
3. **Fund** — calldata for `createSoloBounty` / `createOpenBounty` is built
   in-browser from the official ABI, simulated via `eth_call`, displayed,
   then sent via EIP-5792 `wallet_sendCalls` (fallback
   `eth_sendTransaction`). Byte-for-byte identical to poidh's own
   `prepare_create_bounty` output for the example draft (tested).
4. **Manage** — load any bounty URL; claims are read on-chain via
   `getClaimsByBountyId(onChainId, 0)` and ABI-decoded in-browser (the
   public `/data` claim ids are global ids, not on-chain ids — using them
   in `acceptClaim` would target the wrong claim). Solo: `acceptClaim`.
   Open: `submitClaimForVote` + `resolveVote`. Plus `withdraw()` and a
   `pendingWithdrawals(address)` check.
5. **NFT home** — accepting mints the claim NFT to the issuer (the 7702
   account). To move it into a Safe afterwards, the app verifies
   `ownerOf(tokenId)` first, then sends `transferFrom` (no receiver hook,
   so Safes accept it).

### Safe / ERC-4337 route

A pure contract wallet cannot be issuer today; no frontend can change that
without inserting an intermediary key. Instead of an "operator sleeve"
ephemeral EOA (a key that can be lost or left holding the NFT), the app
exports a Safe Transaction Builder batch that funds a 7702 account the
user already controls. That account issues and manages; the NFT is then
transferred into the Safe (step 5). The Safe never gives up custody of
more than the bounty amount, and no new key exists.

## Supported smart wallets

- **EIP-7702 smart accounts** (e.g. MetaMask Smart Accounts and other
  7702-delegated accounts): full direct lifecycle. This is the primary
  supported implementation.
- **Safe**: Transaction Builder batch export + NFT transfer home;
  `manifest.json` included for Safe App listing.
- **ERC-4337 / other contract wallets**: detected and routed to the same
  honest export path; EIP-5792 `wallet_sendCalls` is used whenever the
  wallet offers it, and `wallet_getCapabilities` is probed and shown.

## Security assumptions & limitations

- No intermediary accounts, delegation, relayers, modules, or backend.
  The only signer is the user's wallet; every call is simulated and its
  calldata shown/copyable before signing.
- Contract addresses come from poidh's own app config: Base/Arbitrum core
  `0x5555fa783936c260f77385b4e153b9725fef1719`, NFT
  `0x27E117Cc9A8DA363442e7Bd0618939E3EEEACF6A`; mainnet core
  `0xE731dFadBFf20542E10D09D26Fc71445C70d4232`, NFT
  `0x9c5F45D5e1382e4058D334d93C6c01442012a4D9`.
- `eth_call` simulation cannot reproduce the origin check (see above);
  bytecode classification covers that gap, but a wallet that lies about
  its account type can still produce a reverting transaction — it cannot
  lose funds beyond gas, since creation is a single call.
- Draft reading depends on a public IPFS gateway; pasted-JSON fallback is
  built in. Bounty reading depends on poidh's public `/data`.
- Not yet done: a live mainnet lifecycle with a real 7702 wallet (would
  spend real ETH on a test bounty). Everything below is verified without
  sending value.

## Verification (reproducible)

Headless tests run against live Base + poidh APIs, 7/7 passing:

- `createOpenBounty` calldata for the #1608 example draft is byte-identical
  to poidh MCP `prepare_create_bounty` output (same `to`, `value`, `data`).
- Draft CID resolves via IPFS gateway with CORS `*`; draft `/data` has no
  CORS header; bounty `/data` has CORS `*`; MCP rejects browser origins
  (`Origin not allowed`) — hence in-browser calldata encoding.
- Bytecode classification: EOA / `0xef0100…` 7702 / contract.
- `getClaimsByBountyId(622, 0)` decoded in-browser: the 4 live claims of
  bounty #1608 with correct on-chain ids, issuers, and titles.
- `eth_call` simulation of `createSoloBounty` from an EOA succeeds.
- `prepare_create_bounty` from a real Safe proxy is refused by poidh's API
  (the contract-issuer rule).

## Run it

Open `index.html` in any browser, or serve the folder statically:
`python3 -m http.server`. No build step, no dependencies.
