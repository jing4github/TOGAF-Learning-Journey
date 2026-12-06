// Extracts the text of a PDF, page by page, using macOS PDFKit (no extra installs).
// Usage: swift tools/extract-pdf-text.swift <input.pdf> > output.txt
// Each page starts with a line "=== PAGE n" (n = PDF page number, counted from 1).
import PDFKit

guard CommandLine.arguments.count == 2,
      let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1])) else {
    FileHandle.standardError.write("Usage: swift extract-pdf-text.swift <input.pdf>\n".data(using: .utf8)!)
    exit(1)
}
for i in 0..<doc.pageCount {
    print("=== PAGE \(i + 1)")
    print(doc.page(at: i)?.string ?? "")
}
