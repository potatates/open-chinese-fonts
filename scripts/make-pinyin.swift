// Writes src/data/pinyin.json, which lets site search understand pinyin
// ("xiawu" finds 霞鹜文楷, "霞鹜xin xihei" finds 霞鹜新晰黑).
//
// Run it after adding fonts or other names (macOS only, uses the Mac's own
// Chinese-to-pinyin converter, nothing to install):
//
//   swift scripts/make-pinyin.swift
//
// The file has two parts:
//   fonts: font id -> pinyin of its Chinese names and other names, e.g.
//          "lxgw-wenkai": "xiawuwenkai|..."
//   chars: every Chinese character in those names -> its pinyin as read in
//          the name ("行" in 志莽行书 -> "xing"), used to turn the Chinese part
//          of a mixed search like "霞鹜xin" into pinyin in the browser.
import Foundation

let root = URL(fileURLWithPath: CommandLine.arguments[0]).deletingLastPathComponent().deletingLastPathComponent()
func readJSON(_ path: String) -> Any {
  try! JSONSerialization.jsonObject(with: Data(contentsOf: root.appendingPathComponent(path)))
}
let fonts = readJSON("src/data/fonts.json") as! [[String: Any]]
let aliases = readJSON("src/data/aliases.json") as! [String: Any]

func isHan(_ c: Character) -> Bool {
  c.unicodeScalars.allSatisfy { (0x3400...0x9FFF).contains($0.value) || (0xF900...0xFAFF).contains($0.value) || (0x20000...0x2FFFF).contains($0.value) }
}
func toPinyin(_ s: String) -> [String] {
  let latin = s.applyingTransform(.mandarinToLatin, reverse: false)!
  let plain = latin.applyingTransform(.stripDiacritics, reverse: false)!.lowercased()
  return plain.split(separator: " ").map(String.init)
}

var chars: [String: String] = [:]
var out: [String: String] = [:]

for font in fonts {
  let id = font["id"] as! String
  let name = font["name"] as! [String: String]
  var names = [name["zh"] ?? "", name["zhHant"] ?? ""]
  names += (aliases[id] as? [String]) ?? []
  var keys: [String] = []
  for n in names where n.contains(where: isHan) {
    var key = ""
    // Convert each run of Chinese characters on its own, so each syllable
    // lines up with its character; keep digits and letters as they are.
    var run = ""
    func flush() {
      guard !run.isEmpty else { return }
      let syl = toPinyin(run)
      if syl.count == run.count {
        for (c, p) in zip(run, syl) where chars[String(c)] == nil { chars[String(c)] = p }
      }
      key += syl.joined()
      run = ""
    }
    for c in n {
      if isHan(c) { run.append(c) } else { flush(); if c.isLetter || c.isNumber { key += c.lowercased() } }
    }
    flush()
    if !key.isEmpty && !keys.contains(key) { keys.append(key) }
  }
  out[id] = keys.joined(separator: "|")
}

let result: [String: Any] = [
  "_note": "Made by scripts/make-pinyin.swift; run it again after adding fonts or names.",
  "fonts": out,
  "chars": chars,
]
let data = try! JSONSerialization.data(withJSONObject: result, options: [.sortedKeys])
try! data.write(to: root.appendingPathComponent("src/data/pinyin.json"))
print("pinyin for \(out.count) fonts, \(chars.count) characters")
