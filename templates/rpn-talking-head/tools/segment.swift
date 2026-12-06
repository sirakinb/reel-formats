// Person segmentation for every frame of a video with Apple Vision. Writes raw 8-bit masks back to back.
// Usage: tools/segment <video> probe  -> prints mask "W H";  tools/segment <video> | ffmpeg -f rawvideo -pix_fmt gray -s WxH ...
import AVFoundation
import Vision
import CoreImage

let args = CommandLine.arguments
let asset = AVURLAsset(url: URL(fileURLWithPath: args[1]))
let track = asset.tracks(withMediaType: .video)[0]
let reader = try! AVAssetReader(asset: asset)
let out = AVAssetReaderTrackOutput(track: track, outputSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA])
reader.add(out)
reader.startReading()
let probe = args.count > 2 && args[2] == "probe"
let fh = FileHandle.standardOutput
let req = VNGeneratePersonSegmentationRequest()
req.qualityLevel = .accurate
req.outputPixelFormat = kCVPixelFormatType_OneComponent8
var n = 0, mw = 0, mh = 0
while let sb = out.copyNextSampleBuffer() {
  guard let pb = CMSampleBufferGetImageBuffer(sb) else { continue }
  try! VNImageRequestHandler(cvPixelBuffer: pb, options: [:]).perform([req])
  let m = req.results!.first!.pixelBuffer
  CVPixelBufferLockBaseAddress(m, .readOnly)
  mw = CVPixelBufferGetWidth(m); mh = CVPixelBufferGetHeight(m)
  let stride = CVPixelBufferGetBytesPerRow(m)
  let base = CVPixelBufferGetBaseAddress(m)!.assumingMemoryBound(to: UInt8.self)
  var data = Data(capacity: mw * mh)
  for y in 0..<mh { data.append(base + y * stride, count: mw) }
  CVPixelBufferUnlockBaseAddress(m, .readOnly)
  if probe { FileHandle.standardError.write("\(mw) \(mh)\n".data(using: .utf8)!); exit(0) }
  fh.write(data)
  n += 1
}
fh.closeFile()
FileHandle.standardError.write("done \(mw) \(mh) \(n)\n".data(using: .utf8)!)
