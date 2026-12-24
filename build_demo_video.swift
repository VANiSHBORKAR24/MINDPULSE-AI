import Foundation
import AVFoundation
import CoreGraphics
import CoreMedia
import AppKit
import ImageIO

let baseDir = "/Users/vanishborkar/.gemini/antigravity/scratch/TalkGraph_AI"
let framesDir = "/Users/vanishborkar/.gemini/antigravity/brain/9fd16844-5d49-4523-805d-cc5d1e0199c7/scratch/demo_frames"
let assetsDir = baseDir + "/assets"
let outPath = baseDir + "/MindPulse_AI_Demo_Video.mov"
let outURL = URL(fileURLWithPath: outPath)
try? FileManager.default.removeItem(at: outURL)

let W = 1280
let H = 800
let FPS: Int32 = 24

// Coordinates are in video space (1280 x 800, macOS CG origin bottom-left)
// Helper converts top-left 1440x900 UI coordinates into 1280x800 bottom-left CG coordinates
func pt(_ x1440: CGFloat, _ y900: CGFloat) -> CGPoint {
    return CGPoint(x: x1440 * (1280.0 / 1440.0), y: CGFloat(H) - y900 * (800.0 / 900.0))
}

struct DemoClip {
    let file: String?
    let chapter: String
    let headline: String
    let caption: String
    let duration: Double
    let cursorFrom: CGPoint
    let cursorTo: CGPoint
    let clickAtProgress: Double? // triggers ripple ring
    let crossfade: Bool
}

let clips: [DemoClip] = [
    DemoClip(file: "01_splash.png", chapter: "01 • BRAND LAUNCH",
             headline: "MindPulse AI — Visual Study Operating System",
             caption: "One-click localhost launcher (Zero Terminal) • SmartFab IDEA Lab (IDEAL0336SAC292023)",
             duration: 2.5, cursorFrom: pt(720, 450), cursorTo: pt(720, 450), clickAtProgress: nil, crossfade: true),

    DemoClip(file: "02_login_portal.png", chapter: "02 • LOCALHOST PORTAL",
             headline: "Student Login & Persistent SQLite Session Sync",
             caption: "http://localhost:8765 • One-click student sign-in saves XP, history & weak topics",
             duration: 3.0, cursorFrom: pt(520, 420), cursorTo: pt(945, 595), clickAtProgress: 0.72, crossfade: true),

    DemoClip(file: "03_typing_prompt.png", chapter: "03 • STUDY CANVAS",
             headline: "Instant Topic Input Over Cozy Lofi Study Desk",
             caption: "Natural-language prompts, voice dictation & curated quick-start chips",
             duration: 2.2, cursorFrom: pt(945, 595), cursorTo: pt(650, 845), clickAtProgress: 0.65, crossfade: false),

    DemoClip(file: "04_mindmap_lofi.png", chapter: "03 • STUDY CANVAS",
             headline: "2D Collision-Free Glassmorphic Mind-Map",
             caption: "Contrast-haloed Bezier curves & automatic node relaxation keep text sharp",
             duration: 2.5, cursorFrom: pt(650, 845), cursorTo: pt(665, 92), clickAtProgress: 0.75, crossfade: false),

    DemoClip(file: "05_flowchart_view.png", chapter: "03 • MULTI-LAYOUT ENGINE",
             headline: "Live Switch: Flowchart, Hierarchy Tree & Step Flow",
             caption: "Switch diagram topology in 1 click without losing notes or flashcards",
             duration: 2.2, cursorFrom: pt(665, 92), cursorTo: pt(1035, 38), clickAtProgress: 0.72, crossfade: false),

    DemoClip(file: "06_notes_drawer.png", chapter: "03 • STUDY KIT DRAWER",
             headline: "Auto-Structured Exam Notes, Pros/Cons & Flashcards",
             caption: "Instant downloadable markdown & PDF study sheets synced with the canvas",
             duration: 2.4, cursorFrom: pt(1035, 38), cursorTo: pt(525, 38), clickAtProgress: 0.76, crossfade: false),

    DemoClip(file: "07_agent_idle.png", chapter: "04 • AUTONOMOUS AI AGENT",
             headline: "7-Tool ReAct Study Agent Cockpit",
             caption: "Give any high-level exam goal in English, Hindi, or Hinglish",
             duration: 2.2, cursorFrom: pt(525, 38), cursorTo: pt(858, 255), clickAtProgress: 0.75, crossfade: true),

    DemoClip(file: "08_agent_running.png", chapter: "04 • LIVE TOOL ORCHESTRATION",
             headline: "Executing inspect_memory → search_rag_web → build_mindmap",
             caption: "Live Thought / Tool / Observed trace updates each stage autonomously",
             duration: 2.4, cursorFrom: pt(858, 255), cursorTo: pt(480, 380), clickAtProgress: nil, crossfade: false),

    DemoClip(file: "09_agent_done.png", chapter: "04 • MISSION ACCOMPLISHED",
             headline: "Full Visual Map + Biology Atlas + Hinglish Brief + +40 XP",
             caption: "Kabir speaker narrates exam intuition while adaptive quiz & timer launch",
             duration: 2.8, cursorFrom: pt(480, 380), cursorTo: pt(615, 38), clickAtProgress: 0.78, crossfade: false),

    DemoClip(file: "10_bio_heart.png", chapter: "05 • INTERACTIVE BIO ATLAS",
             headline: "Clickable Anatomical SVG Labs (Heart, Cell, Brain)",
             caption: "Explore every structure visually instead of memorizing flat textbook labels",
             duration: 2.0, cursorFrom: pt(615, 38), cursorTo: pt(525, 585), clickAtProgress: 0.72, crossfade: true),

    DemoClip(file: "11_bio_ventricle.png", chapter: "05 • PART INSPECTION",
             headline: "Inspect Left Ventricle Function & Oxygenation Path",
             caption: "Click any chamber or pill to inspect physiology, or sync straight to Mind-Map",
             duration: 2.0, cursorFrom: pt(525, 585), cursorTo: pt(1025, 112), clickAtProgress: 0.72, crossfade: false),

    DemoClip(file: "12_bio_working_step2.png", chapter: "05 • LIVE WORKING DEMO",
             headline: "Step 2/6: Left Atrium Receives Pulmonary Blood",
             caption: "Real-time step animation highlights active chambers with synchronized narration",
             duration: 2.0, cursorFrom: pt(1025, 112), cursorTo: pt(520, 460), clickAtProgress: nil, crossfade: false),

    DemoClip(file: "13_bio_working_step4.png", chapter: "05 • LIVE WORKING DEMO",
             headline: "Step 4/6: Systemic Oxygen Flow via Aorta",
             caption: "Complete circulation walkthrough linked back to flashcards & revision quiz",
             duration: 2.0, cursorFrom: pt(520, 460), cursorTo: pt(720, 38), clickAtProgress: 0.76, crossfade: false),

    DemoClip(file: "14_teacher_hinglish.png", chapter: "06 • AI CLASSROOM TEACHER",
             headline: "6 Expressive Voices, Duo Podcast & Paste-to-Teach",
             caption: "Links directly to Google/ChatGPT/Claude — paste any answer for whiteboard lessons",
             duration: 2.8, cursorFrom: pt(720, 38), cursorTo: pt(810, 38), clickAtProgress: 0.78, crossfade: true),

    DemoClip(file: "15_rag_vault.png", chapter: "07 • HYBRID RAG VAULT",
             headline: "Client-Side PDF, DOCX & Video TF-IDF Vector Indexing",
             caption: "Extracts chunks locally in Chrome & ranks passages alongside live web knowledge",
             duration: 2.8, cursorFrom: pt(810, 38), cursorTo: pt(1150, 38), clickAtProgress: 0.78, crossfade: true),

    DemoClip(file: "16_rain_music.png", chapter: "08 • FOCUS SANCTUARY",
             headline: "Rainy Night Desk Vibe & 5-Track Web Audio Music Studio",
             caption: "Procedural Lofi Chords, Alpha Focus, Rain, Forest & Fireplace — zero MP3 overhead",
             duration: 3.0, cursorFrom: pt(1150, 38), cursorTo: pt(1130, 38), clickAtProgress: 0.78, crossfade: true),

    DemoClip(file: "17_matcha_quests.png", chapter: "09 • HABITS & GAMIFICATION",
             headline: "Matcha Cafe Vibe, Lumi Buddy & Daily XP Quests",
             caption: "Habit loops, mastery ranks, and persistent weak-spot tracking drive consistency",
             duration: 2.6, cursorFrom: pt(1130, 38), cursorTo: pt(945, 38), clickAtProgress: 0.75, crossfade: true),

    DemoClip(file: "18_quiz_question.png", chapter: "09 • ACTIVE RECALL QUIZ",
             headline: "Adaptive Multiple-Choice Quiz Prioritizing Weak Spots",
             caption: "Every wrong answer logs automatically so the AI Agent revises it later",
             duration: 2.0, cursorFrom: pt(945, 38), cursorTo: pt(1240, 325), clickAtProgress: 0.75, crossfade: false),

    DemoClip(file: "19_quiz_win.png", chapter: "09 • INSTANT FEEDBACK",
             headline: "Correct! +25 XP Earned & Mastery Streak Updated",
             caption: "Progress syncs cleanly to localhost SQLite DB across study sessions",
             duration: 2.4, cursorFrom: pt(1240, 325), cursorTo: pt(1240, 325), clickAtProgress: nil, crossfade: false),

    DemoClip(file: nil, chapter: "AICTE IDEA LAB • LNCT BHOPAL (M.P.)",
             headline: "MindPulse AI — Think Visual. Learn Autonomously.",
             caption: "Submitted by Vanish Borkar  |  IDEA Lab ID: IDEAL0336SAC292023  |  SmartFab Internship",
             duration: 4.0, cursorFrom: pt(640, 400), cursorTo: pt(640, 400), clickAtProgress: nil, crossfade: true)
]

func loadCGImage(_ path: String) -> CGImage? {
    guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil) else { return nil }
    return CGImageSourceCreateImageAtIndex(src, 0, nil)
}

var loadedImages: [Int: CGImage] = [:]
for (i, c) in clips.enumerated() {
    if let fn = c.file, let img = loadCGImage(framesDir + "/" + fn) {
        loadedImages[i] = img
    }
}
let lnctLogo = loadCGImage(assetsDir + "/lnct_logo.png")
let aictePair = loadCGImage(assetsDir + "/aicte_idealab_pair.png")

let totalDuration = clips.reduce(0.0) { $0 + $1.duration }
var clipStarts: [Double] = []
var acc = 0.0
for c in clips { clipStarts.append(acc); acc += c.duration }

func clipAt(time t: Double) -> (Int, Double, DemoClip) {
    for i in 0..<clips.count {
        let s = clipStarts[i], e = s + clips[i].duration
        if t < e || i == clips.count - 1 {
            return (i, max(0.0, min(1.0, (t - s) / clips[i].duration)), clips[i])
        }
    }
    return (0, 0, clips[0])
}

func easeInOut(_ x: Double) -> CGFloat {
    let t = max(0.0, min(1.0, x))
    return CGFloat(t < 0.5 ? 2*t*t : 1 - pow(-2*t + 2, 2)/2)
}

func drawClipScene(_ ctx: CGContext, idx: Int, alpha: CGFloat, prog: Double) {
    ctx.saveGState()
    ctx.setAlpha(alpha)
    if let img = loadedImages[idx] {
        // Gentle subtle focus breathing only (keeps text razor sharp!)
        let z: CGFloat = 1.0 + 0.014 * CGFloat(prog)
        let dw = CGFloat(W) * z, dh = CGFloat(H) * z
        ctx.draw(img, in: CGRect(x: (CGFloat(W)-dw)*0.5, y: (CGFloat(H)-dh)*0.5, width: dw, height: dh))
    } else {
        // Closing slate with institutional logos
        let colors = [CGColor(red: 0.98, green: 0.97, blue: 0.95, alpha: 1),
                      CGColor(red: 0.93, green: 0.95, blue: 0.99, alpha: 1)] as CFArray
        if let grad = CGGradient(colorsSpace: CGColorSpaceCreateDeviceRGB(), colors: colors, locations: [0, 1]) {
            ctx.drawLinearGradient(grad, start: CGPoint(x: 0, y: H), end: CGPoint(x: W, y: 0), options: [])
        }
        if let l1 = lnctLogo {
            ctx.draw(l1, in: CGRect(x: CGFloat(W)/2 - 190, y: CGFloat(H)/2 + 125, width: 120, height: 120))
        }
        if let l2 = aictePair {
            ctx.draw(l2, in: CGRect(x: CGFloat(W)/2 - 20, y: CGFloat(H)/2 + 132, width: 205, height: 112))
        }
    }
    ctx.restoreGState()
}

func drawCursorAndRipple(_ ctx: CGContext, c: DemoClip, prog: Double) {
    guard c.file != nil else { return }
    let moveT = easeInOut(min(1.0, prog / 0.68))
    let px = c.cursorFrom.x + (c.cursorTo.x - c.cursorFrom.x) * moveT
    let py = c.cursorFrom.y + (c.cursorTo.y - c.cursorFrom.y) * moveT

    if let clickP = c.clickAtProgress, prog >= clickP {
        let dt = (prog - clickP) / max(0.05, 1.0 - clickP)
        if dt < 1.0 {
            let rad = CGFloat(8.0 + 34.0 * dt)
            let a = CGFloat(max(0.0, 1.0 - dt))
            ctx.saveGState()
            ctx.setStrokeColor(CGColor(red: 0.23, green: 0.51, blue: 0.96, alpha: a * 0.9))
            ctx.setLineWidth(3.2)
            ctx.strokeEllipse(in: CGRect(x: px - rad, y: py - rad, width: rad*2, height: rad*2))
            ctx.restoreGState()
        }
    }

    // Crisp macOS vector arrow cursor (hotspot at px, py)
    ctx.saveGState()
    ctx.beginPath()
    ctx.move(to: CGPoint(x: px, y: py))
    ctx.addLine(to: CGPoint(x: px, y: py - 24))
    ctx.addLine(to: CGPoint(x: px + 6.5, y: py - 18.5))
    ctx.addLine(to: CGPoint(x: px + 11.5, y: py - 28))
    ctx.addLine(to: CGPoint(x: px + 15.2, y: py - 26.2))
    ctx.addLine(to: CGPoint(x: px + 10.2, y: py - 16.5))
    ctx.addLine(to: CGPoint(x: px + 17.5, y: py - 16.5))
    ctx.closePath()
    ctx.setFillColor(CGColor(red: 0.06, green: 0.09, blue: 0.16, alpha: 0.96))
    ctx.fillPath()

    ctx.beginPath()
    ctx.move(to: CGPoint(x: px, y: py))
    ctx.addLine(to: CGPoint(x: px, y: py - 24))
    ctx.addLine(to: CGPoint(x: px + 6.5, y: py - 18.5))
    ctx.addLine(to: CGPoint(x: px + 11.5, y: py - 28))
    ctx.addLine(to: CGPoint(x: px + 15.2, y: py - 26.2))
    ctx.addLine(to: CGPoint(x: px + 10.2, y: py - 16.5))
    ctx.addLine(to: CGPoint(x: px + 17.5, y: py - 16.5))
    ctx.closePath()
    ctx.setStrokeColor(CGColor(red: 1, green: 1, blue: 1, alpha: 0.98))
    ctx.setLineWidth(2.0)
    ctx.strokePath()
    ctx.restoreGState()
}

func drawOverlayChrome(_ ctx: CGContext, c: DemoClip, prog: Double, globalT: Double) {
    let isClosing = (c.file == nil)
    let boxW: CGFloat = isClosing ? 880 : 730
    let boxH: CGFloat = isClosing ? 130 : 88
    let bx: CGFloat = isClosing ? (CGFloat(W) - boxW) / 2 : 26
    let by: CGFloat = isClosing ? CGFloat(H)/2 - 90 : 22

    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: false)

    let rect = NSRect(x: bx, y: by, width: boxW, height: boxH)
    let path = NSBezierPath(roundedRect: rect, xRadius: 14, yRadius: 14)
    if isClosing {
        NSColor(calibratedRed: 1, green: 1, blue: 1, alpha: 0.96).setFill()
        path.fill()
        NSColor(calibratedRed: 0.11, green: 0.21, blue: 0.36, alpha: 0.28).setStroke()
    } else {
        NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 0.88).setFill()
        path.fill()
        NSColor(calibratedRed: 0.35, green: 0.48, blue: 0.95, alpha: 0.72).setStroke()
    }
    path.lineWidth = 1.4
    path.stroke()

    let padX = bx + 18
    let badgeCol = isClosing ? NSColor(calibratedRed: 0.60, green: 0.11, blue: 0.11, alpha: 1) : NSColor(calibratedRed: 0.35, green: 0.80, blue: 0.98, alpha: 1)
    let headCol = isClosing ? NSColor(calibratedRed: 0.07, green: 0.09, blue: 0.15, alpha: 1) : NSColor.white
    let subCol = isClosing ? NSColor(calibratedRed: 0.28, green: 0.33, blue: 0.41, alpha: 1) : NSColor(calibratedRed: 0.82, green: 0.86, blue: 0.92, alpha: 1)

    (c.chapter as NSString).draw(at: NSPoint(x: padX, y: by + boxH - 25), withAttributes: [
        .font: NSFont.systemFont(ofSize: 11, weight: .bold),
        .foregroundColor: badgeCol
    ])
    (c.headline as NSString).draw(at: NSPoint(x: padX, y: by + boxH - (isClosing ? 64 : 52)), withAttributes: [
        .font: NSFont.systemFont(ofSize: isClosing ? 25 : 19, weight: .heavy),
        .foregroundColor: headCol
    ])
    (c.caption as NSString).draw(at: NSPoint(x: padX, y: by + (isClosing ? 22 : 14)), withAttributes: [
        .font: NSFont.systemFont(ofSize: isClosing ? 14 : 12.2, weight: .medium),
        .foregroundColor: subCol
    ])

    NSGraphicsContext.restoreGraphicsState()

    // Bottom progress bar
    ctx.setFillColor(CGColor(red: 0.22, green: 0.65, blue: 0.97, alpha: 0.95))
    ctx.fill(CGRect(x: 0, y: 0, width: CGFloat(W) * CGFloat(globalT / totalDuration), height: 4))
}

var vDesc: CMVideoFormatDescription?
CMVideoFormatDescriptionCreate(allocator: nil, codecType: kCMVideoCodecType_JPEG, width: Int32(W), height: Int32(H), extensions: nil, formatDescriptionOut: &vDesc)

let writer = try AVAssetWriter(outputURL: outURL, fileType: .mov)
let videoInput = AVAssetWriterInput(mediaType: .video, outputSettings: nil, sourceFormatHint: vDesc)
videoInput.expectsMediaDataInRealTime = false
writer.add(videoInput)

let sampleRate: Double = 44100.0
let audioInput = AVAssetWriterInput(mediaType: .audio, outputSettings: [
    AVFormatIDKey: kAudioFormatMPEG4AAC,
    AVSampleRateKey: sampleRate,
    AVNumberOfChannelsKey: 2
])
audioInput.expectsMediaDataInRealTime = false
writer.add(audioInput)

guard writer.startWriting() else { fatalError("Writer failed: \(String(describing: writer.error))") }
writer.startSession(atSourceTime: .zero)

let chords: [[Double]] = [
    [261.63, 329.63, 392.00, 493.88],
    [220.00, 261.63, 329.63, 392.00],
    [174.61, 220.00, 261.63, 329.63],
    [196.00, 246.94, 293.66, 329.63]
]
let melodyNotes: [Double] = [523.25, 659.25, 587.33, 493.88, 440.00, 523.25, 392.00, 493.88]

func makeAudioSampleBuffer(startSample: Int64, frameCount: Int) -> CMSampleBuffer? {
    let channels = 2, bytesPerFrame = 4
    var data = Data(count: frameCount * bytesPerFrame)
    data.withUnsafeMutableBytes { rawPtr in
        let ptr = rawPtr.bindMemory(to: Int16.self).baseAddress!
        for i in 0..<frameCount {
            let t = Double(startSample + Int64(i)) / sampleRate
            let barDur = 2.4
            let barIdx = Int(t / barDur)
            let barT = t - Double(barIdx) * barDur
            let ch = chords[barIdx % chords.count]
            let chordEnv = min(1.0, barT / 0.08) * exp(-barT * 0.9)
            var s = 0.0
            for (k, freq) in ch.enumerated() {
                let detune = 1.0 + Double(k - 1) * 0.0012
                s += sin(2.0 * .pi * freq * detune * t) * 0.085 * chordEnv
                s += sin(4.0 * .pi * freq * t) * 0.015 * chordEnv
            }
            let mSlot = Int(t / 1.2)
            let mT = t - Double(mSlot) * 1.2
            let mFreq = melodyNotes[mSlot % melodyNotes.count]
            let mEnv = min(1.0, mT / 0.04) * exp(-mT * 2.1)
            s += sin(2.0 * .pi * mFreq * t) * 0.06 * mEnv

            let fadeIn = min(1.0, t / 0.8)
            let fadeOut = min(1.0, max(0.0, (totalDuration - t) / 1.5))
            s *= fadeIn * fadeOut
            let clamped = max(-0.9, min(0.9, s))
            ptr[i*2] = Int16(clamped * 32000.0)
            ptr[i*2 + 1] = Int16(clamped * 31500.0)
        }
    }
    var fmt: CMAudioFormatDescription?
    var asbd = AudioStreamBasicDescription(mSampleRate: sampleRate, mFormatID: kAudioFormatLinearPCM,
                                           mFormatFlags: kAudioFormatFlagIsSignedInteger | kAudioFormatFlagIsPacked,
                                           mBytesPerPacket: 4, mFramesPerPacket: 1, mBytesPerFrame: 4, mChannelsPerFrame: 2, mBitsPerChannel: 16, mReserved: 0)
    CMAudioFormatDescriptionCreate(allocator: kCFAllocatorDefault, asbd: &asbd, layoutSize: 0, layout: nil, magicCookieSize: 0, magicCookie: nil, extensions: nil, formatDescriptionOut: &fmt)
    var bb: CMBlockBuffer?
    CMBlockBufferCreateWithMemoryBlock(allocator: kCFAllocatorDefault, memoryBlock: nil, blockLength: data.count, blockAllocator: nil, customBlockSource: nil, offsetToData: 0, dataLength: data.count, flags: 0, blockBufferOut: &bb)
    guard let block = bb else { return nil }
    _ = data.withUnsafeBytes { raw in CMBlockBufferReplaceDataBytes(with: raw.baseAddress!, blockBuffer: block, offsetIntoDestination: 0, dataLength: data.count) }
    var sb: CMSampleBuffer?
    CMAudioSampleBufferCreateReadyWithPacketDescriptions(allocator: kCFAllocatorDefault, dataBuffer: block, formatDescription: fmt!, sampleCount: frameCount, presentationTimeStamp: CMTime(value: startSample, timescale: Int32(sampleRate)), packetDescriptions: nil, sampleBufferOut: &sb)
    return sb
}

func makeJpegSampleBuffer(_ cgImg: CGImage, pts: CMTime, dur: CMTime) -> CMSampleBuffer? {
    let jpg = NSMutableData()
    guard let dest = CGImageDestinationCreateWithData(jpg, "public.jpeg" as CFString, 1, nil) else { return nil }
    CGImageDestinationAddImage(dest, cgImg, [kCGImageDestinationLossyCompressionQuality: 0.84] as CFDictionary)
    guard CGImageDestinationFinalize(dest) else { return nil }
    var bb: CMBlockBuffer?
    CMBlockBufferCreateWithMemoryBlock(allocator: kCFAllocatorDefault, memoryBlock: nil, blockLength: jpg.length, blockAllocator: nil, customBlockSource: nil, offsetToData: 0, dataLength: jpg.length, flags: 0, blockBufferOut: &bb)
    guard let block = bb else { return nil }
    CMBlockBufferReplaceDataBytes(with: jpg.bytes, blockBuffer: block, offsetIntoDestination: 0, dataLength: jpg.length)
    var timing = CMSampleTimingInfo(duration: dur, presentationTimeStamp: pts, decodeTimeStamp: .invalid)
    var sz = jpg.length
    var sb: CMSampleBuffer?
    CMSampleBufferCreateReady(allocator: kCFAllocatorDefault, dataBuffer: block, formatDescription: vDesc, sampleCount: 1, sampleTimingEntryCount: 1, sampleTimingArray: &timing, sampleSizeEntryCount: 1, sampleSizeArray: &sz, sampleBufferOut: &sb)
    return sb
}

let cs = CGColorSpaceCreateDeviceRGB()
guard let frameCtx = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: W * 4, space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedFirst.rawValue) else { fatalError("CGContext failed") }

let totalFrames = Int(totalDuration * Double(FPS))
let totalAudioSamples = Int64(totalDuration * sampleRate)
let chunkSamples = 4096
let frameDur = CMTime(value: 1, timescale: FPS)
let doneGroup = DispatchGroup()

doneGroup.enter()
let videoQueue = DispatchQueue(label: "mp.vid")
var frameIdx = 0
videoInput.requestMediaDataWhenReady(on: videoQueue) {
    while videoInput.isReadyForMoreMediaData {
        if frameIdx >= totalFrames { videoInput.markAsFinished(); doneGroup.leave(); return }
        autoreleasepool {
            let t = Double(frameIdx) / Double(FPS)
            let (sIdx, prog, sc) = clipAt(time: t)
            frameCtx.setFillColor(CGColor(red: 0.04, green: 0.05, blue: 0.10, alpha: 1))
            frameCtx.fill(CGRect(x: 0, y: 0, width: W, height: H))
            let elapsed = t - clipStarts[sIdx]
            if sc.crossfade && sIdx > 0 && elapsed < 0.35 {
                let b = CGFloat(elapsed / 0.35)
                drawClipScene(frameCtx, idx: sIdx - 1, alpha: 1.0 - b, prog: 1.0)
                drawClipScene(frameCtx, idx: sIdx, alpha: b, prog: prog)
            } else {
                drawClipScene(frameCtx, idx: sIdx, alpha: 1.0, prog: prog)
            }
            drawCursorAndRipple(frameCtx, c: sc, prog: prog)
            drawOverlayChrome(frameCtx, c: sc, prog: prog, globalT: t)
            if let cg = frameCtx.makeImage(), let sb = makeJpegSampleBuffer(cg, pts: CMTime(value: Int64(frameIdx), timescale: FPS), dur: frameDur) {
                videoInput.append(sb)
            }
        }
        frameIdx += 1
    }
}

doneGroup.enter()
let audioQueue = DispatchQueue(label: "mp.aud")
var curAud: Int64 = 0
audioInput.requestMediaDataWhenReady(on: audioQueue) {
    while audioInput.isReadyForMoreMediaData {
        if curAud >= totalAudioSamples { audioInput.markAsFinished(); doneGroup.leave(); return }
        autoreleasepool {
            let rem = Int(min(Int64(chunkSamples), totalAudioSamples - curAud))
            if let asb = makeAudioSampleBuffer(startSample: curAud, frameCount: rem) { audioInput.append(asb) }
            curAud += Int64(rem)
        }
    }
}

doneGroup.wait()
let sem = DispatchSemaphore(value: 0)
writer.finishWriting { sem.signal() }
sem.wait()
print("Built Interactive Demo MOV:", outPath, "duration_sec:", totalDuration, "status:", writer.status.rawValue)
