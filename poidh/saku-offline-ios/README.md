# Saku — Offline AI Research for iPhone

*Saku* is Indonesian for "pocket": a research assistant that lives in your pocket
and works with the network completely off.

## Run it now (no install)

Open `index.html` in Safari on iPhone (or any browser). After the page loads,
turn on airplane mode — search, cited answers, compare mode, notes and the
built-in evaluation all keep working, because the corpus and the BM25 index
ship inside the single HTML file. Use **Share → Add to Home Screen** to
install it like an app.

## What it does

- **48-article bundled corpus** (science, health, economics, geography,
  technology, food), written for this app with conservative, checkable facts.
- **BM25 retrieval on-device**; answers are composed extractively from the
  best-matching passages and every claim carries a numbered citation.
- **Refuses to guess**: low relevance or low query-term coverage returns an
  honest "not in my corpus" instead of a hallucination.
- **Compare mode** for two topics side by side, from cited passages.
- **Notes** in `localStorage`, exportable as Markdown. Nothing leaves the phone.
- **Built-in evaluation**: 12 fixed questions run live against the index
  (12/12 top-1 in our headless test of the same code).

## Native iOS source

`SakuApp.swift` is the same architecture as a SwiftUI app: bundled
`corpus.json`, BM25 index, extractive cited answers, and an `AnswerEngine`
protocol where an on-device model (Apple Foundation Models on iOS 26+, or a
bundled GGUF via llama.cpp) can be plugged in without weakening the citation
layer. To build: create an iOS App project in Xcode, replace the app file
with `SakuApp.swift`, add a `corpus.json` with `{id,title,tags,body}` objects
(the 48 articles in `index.html`), and run on device. No network entitlement
is needed; there are no URLSession calls anywhere in the source.

## Honest limits

- The web build is the runnable demo; there is no App Store binary.
- The Swift source was not compiled in the Linux environment that produced
  this submission — it is provided for Xcode, clearly labelled as such.
- The corpus is curated and finite by design: depth and trust over breadth.
  The architecture scales to thousands of articles (the index is in-memory
  BM25), but this submission ships exactly the 48 articles it claims.

## Relation to the bounty

Built for poidh base/1405, "Build the BEST Offline Ai Research App for IOS",
following the referenced offline-research requirements in an iOS-compatible
way: fully offline after install, no API calls or remote inference, useful
explanation/comparison over a documented corpus, public source in this
repository, reproducible from these files.
