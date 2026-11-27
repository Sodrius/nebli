import Foundation
import AppKit
import PDFKit
let pdf = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
let index = Int(CommandLine.arguments[2])!
let page = pdf.page(at: index)!
let box = page.bounds(for: .mediaBox)
let scale: CGFloat = 1.5
let image = NSImage(size: NSSize(width: box.width * scale, height: box.height * scale))
image.lockFocus()
NSColor.white.setFill()
NSRect(origin: .zero, size: image.size).fill()
let transform = AffineTransform(scaleByX: scale, byY: scale)
page.draw(with: .mediaBox, to: NSGraphicsContext.current!.cgContext)
image.unlockFocus()
let png = NSBitmapImageRep(data: image.tiffRepresentation!)!.representation(using: .png, properties: [:])!
try! png.write(to: URL(fileURLWithPath: CommandLine.arguments[3]))
