// Prints the text layer of the case-study PDF to stdout (macOS, uses PDFKit; no installs needed).
//
//   swift tools/extract-pdf-text.swift "$HOME/Downloads/Re-imagining Yanki.pdf" > /tmp/yanki-pdf-text.txt
//   python3 tools/verify-content.py --pdf-text /tmp/yanki-pdf-text.txt
//
// The raw output contains kerning artifacts (spaces inside words) and UI strings from screenshots;
// the verify script ignores whitespace when matching, so it can confirm the transcript letter-for-letter.
import Foundation
import PDFKit

let args = CommandLine.arguments
guard args.count > 1, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    FileHandle.standardError.write("usage: swift tools/extract-pdf-text.swift <path-to-pdf>\n".data(using: .utf8)!)
    exit(1)
}
for i in 0..<doc.pageCount {
    print(doc.page(at: i)?.string ?? "")
}
