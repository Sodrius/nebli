import AppKit
import PDFKit
let src = URL(fileURLWithPath: CommandLine.arguments[1])
let pageNumber = Int(CommandLine.arguments[2])!
let out = URL(fileURLWithPath: CommandLine.arguments[3])
guard let doc = PDFDocument(url: src), let page = doc.page(at: pageNumber-1) else { fatalError("PDF/page unavailable") }
let bounds = page.bounds(for: .mediaBox)
let width: CGFloat = 1500
let size = NSSize(width: width, height: width * bounds.height / bounds.width)
let img = page.thumbnail(of: size, for: .mediaBox)
guard let tiff = img.tiffRepresentation, let bitmap = NSBitmapImageRep(data: tiff), let png = bitmap.representation(using: .png, properties: [:]) else { fatalError("render failed") }
try png.write(to: out)
print(out.path)
