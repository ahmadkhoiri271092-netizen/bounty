// Saku — Offline AI Research for iPhone
// Native SwiftUI version of the architecture demonstrated by index.html in this folder.
//
// Design rules (mirroring the referenced offline-research requirements, iOS-compatible):
//  - Fully offline after install: no URLSession, no API calls, no analytics.
//  - The corpus ships in the app bundle; retrieval is BM25 over an in-memory index.
//  - Answers are extractive and cited: the app never states a fact that is not in a source.
//  - An optional on-device language model can be plugged in behind `AnswerEngine`
//    (e.g. Apple Foundation Models on iOS 26+, or a bundled GGUF via llama.cpp),
//    but retrieval + citations remain the ground truth layer.
//
// NOTE: provided as source for Xcode. It was not compiled in the Linux environment
// that produced this submission; the runnable demo is index.html (Safari / Add to Home Screen).

import SwiftUI

// MARK: - Corpus

struct Article: Identifiable, Codable {
    let id: Int
    let title: String
    let tags: String
    let body: String
}

enum Corpus {
    /// In production this loads `corpus.json` from the app bundle (same 48 articles as the web build).
    static func load() -> [Article] {
        guard let url = Bundle.main.url(forResource: "corpus", withExtension: "json"),
              let data = try? Data(contentsOf: url),
              let articles = try? JSONDecoder().decode([Article].self, from: data)
        else { return [] }
        return articles
    }
}

// MARK: - Tokenising + BM25

enum Tokenizer {
    static let stopwords: Set<String> = [
        "the","a","an","and","or","of","to","in","is","are","was","were","be","been",
        "it","its","this","that","with","for","on","as","by","at","from","how","why",
        "what","when","do","does","did","can","could","should","would","tell","about",
        "please","explain","describe","give","know","want","like","just","really"
    ]
    static func tokens(_ text: String) -> [String] {
        text.lowercased()
            .components(separatedBy: CharacterSet.alphanumerics.inverted)
            .filter { $0.count > 2 && !stopwords.contains($0) }
    }
}

struct BM25Index {
    let articles: [Article]
    private let docTokens: [[String]]
    private let docFreq: [String: Int]
    private let avgLen: Double

    init(articles: [Article]) {
        self.articles = articles
        self.docTokens = articles.map {
            Tokenizer.tokens($0.title + " " + $0.title + " " + $0.tags + " " + $0.body)
        }
        var df: [String: Int] = [:]
        for tokens in docTokens { for term in Set(tokens) { df[term, default: 0] += 1 } }
        self.docFreq = df
        self.avgLen = docTokens.isEmpty ? 1
            : Double(docTokens.reduce(0) { $0 + $1.count }) / Double(docTokens.count)
    }

    struct Hit { let article: Article; let score: Double }

    func search(_ query: String, limit: Int = 3) -> [Hit] {
        let terms = Array(Set(Tokenizer.tokens(query)))
        guard !terms.isEmpty else { return [] }
        let n = Double(articles.count)
        var hits: [Hit] = []
        for (i, tokens) in docTokens.enumerated() {
            var tf: [String: Int] = [:]
            for t in tokens { tf[t, default: 0] += 1 }
            var score = 0.0
            for term in terms {
                guard let f = tf[term], let df = docFreq[term] else { continue }
                let idf = log(1 + (n - Double(df) + 0.5) / (Double(df) + 0.5))
                let denom = Double(f) + 1.2 * (1 - 0.75 + 0.75 * Double(tokens.count) / avgLen)
                score += idf * (Double(f) * 2.2) / denom
            }
            if score > 0 { hits.append(Hit(article: articles[i], score: score)) }
        }
        return Array(hits.sorted { $0.score > $1.score }.prefix(limit))
    }
}

// MARK: - Answer engine (extractive by default; on-device LLM optional)

protocol AnswerEngine {
    func answer(question: String, hits: [BM25Index.Hit]) -> String
}

/// Default engine: composes the answer only from cited passages. Cannot hallucinate
/// beyond the corpus, and refuses when retrieval confidence/coverage is too low.
struct ExtractiveEngine: AnswerEngine {
    func answer(question: String, hits: [BM25Index.Hit]) -> String {
        guard let top = hits.first, top.score >= 2.8 else {
            return "I don't have that in my offline corpus yet — and I won't guess."
        }
        return hits.enumerated().map { i, hit in
            let sentences = hit.article.body.components(separatedBy: ". ")
            let excerpt = sentences.prefix(2).joined(separator: ". ")
            return excerpt + " [\(i + 1)]"
        }.joined(separator: "\n\n")
    }
}

// MARK: - App

@main
struct SakuApp: App {
    var body: some Scene { WindowGroup { ContentView() } }
}

struct ContentView: View {
    @State private var question = ""
    @State private var answerText = ""
    @State private var sources: [BM25Index.Hit] = []
    private let index = BM25Index(articles: Corpus.load())
    private let engine: AnswerEngine = ExtractiveEngine()

    var body: some View {
        NavigationStack {
            VStack(spacing: 14) {
                HStack {
                    TextField("Ask anything in the corpus…", text: $question)
                        .textFieldStyle(.roundedBorder)
                        .autocorrectionDisabled()
                    Button("Ask") { ask() }
                }
                ScrollView {
                    Text(answerText).frame(maxWidth: .infinity, alignment: .leading)
                    if !sources.isEmpty {
                        Divider()
                        ForEach(Array(sources.enumerated()), id: \.offset) { i, hit in
                            Text("[\(i + 1)] \(hit.article.title) — relevance \(hit.score, specifier: "%.2f")")
                                .font(.footnote).foregroundStyle(.secondary)
                                .frame(maxWidth: .infinity, alignment: .leading)
                        }
                    }
                }
                Text("Offline · \(index.articles.count) bundled articles · 0 network requests")
                    .font(.caption).foregroundStyle(.secondary)
            }
            .padding()
            .navigationTitle("Saku")
        }
    }

    private func ask() {
        let hits = index.search(question)
        sources = hits
        answerText = engine.answer(question: question, hits: hits)
    }
}
