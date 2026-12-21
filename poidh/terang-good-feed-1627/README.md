# TERANG — only good things happening in the world

Single-file web app for poidh bounty base/1627. Open `index.html` — no build step, no account.

- Live-fetches RSS from Positive News, Good News Network, Reasons to be Cheerful and The Optimist Daily (via rss2json), re-checks every 15 minutes.
- Holds back doom/outrage-vocabulary headlines, dedupes across sources, keeps publisher + original-source link on every card. Headlines are never rewritten.
- Daily "three good things", category filters, search, save/bookmark, shareable `?story=` links, reader-added stories (marked unvetted, stored locally).
- Honest fallback: if live feeds are unreachable, shows recent verified stories and says so.
