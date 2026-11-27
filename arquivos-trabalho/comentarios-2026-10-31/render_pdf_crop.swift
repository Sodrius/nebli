import Foundation
import AppKit
import PDFKit
let pdf = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
let page = pdf.page(at: Int(CommandLine.arguments[2])!)!
let x = CGFloat(Double(CommandLine.arguments[3])!)
let y = CGFloat(Double(CommandLine.arguments[4])!)
let w = CGFloat(Double(CommandLine.arguments[5])!)
let h = CGFloat(Double(CommandLine.arguments[6])!)
let scale = CGFloat(Double(CommandLine.arguments[7])!)
let img = NSImage(size: NSSize(width:w*scale,height:h*scale))
img.lockFocus()
let ctx=NSGraphicsContext.current!.cgContext
NSColor.white.setFill();NSRect(origin:.zero,size:img.size).fill()
ctx.scaleBy(x:scale,y:scale)
ctx.translateBy(x:-x,y:-y)
page.draw(with:.mediaBox,to:ctx)
img.unlockFocus()
let png=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
try! png.write(to:URL(fileURLWithPath:CommandLine.arguments[8]))
