import Foundation
import PDFKit
import Vision
import AppKit

// usage: ocr <pdf> <outfile> <firstPage> <lastPage>
let a = CommandLine.arguments
guard a.count >= 5, let doc = PDFDocument(url: URL(fileURLWithPath: a[1])) else { exit(1) }
let outPath = a[2]
let first = max(1, Int(a[3]) ?? 1)
let last = min(doc.pageCount, Int(a[4]) ?? doc.pageCount)

if let h = FileHandle(forWritingAtPath: outPath) { try? h.closeFile() }
FileManager.default.createFile(atPath: outPath, contents: nil)

func write(_ s: String) {
    if let h = FileHandle(forWritingAtPath: outPath) {
        h.seekToEndOfFile()
        h.write(s.data(using: .utf8)!)
        try? h.closeFile()
    }
}

for i in (first - 1)..<last {
    guard let page = doc.page(at: i) else { continue }
    let b = page.bounds(for: .mediaBox)
    let w: CGFloat = 1700
    let h = w * b.height / b.width
    let thumb = page.thumbnail(of: CGSize(width: w, height: h), for: .mediaBox)
    var rect = CGRect(origin: .zero, size: thumb.size)
    guard let cg = thumb.cgImage(forProposedRect: &rect, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["en-US"]
    req.usesLanguageCorrection = false
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    do { try handler.perform([req]) } catch { write("\(i+1) ERROR \(error)\n"); continue }
    var lines: [String] = []
    if let obs = req.results {
        for o in obs {
            if let c = o.topCandidates(1).first { lines.append(c.string) }
        }
    }
    write("\n=====PAGE \(i+1)=====\n" + lines.joined(separator: "\n") + "\n")
    if i % 5 == 4 { FileHandle(forWritingAtPath: outPath)?.synchronizeFile() }
}
print("done \(first)-\(last) pages")
