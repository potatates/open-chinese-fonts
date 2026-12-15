// Site search (home page and 对比), forgiving about how people type.
// PostHog showed searches that found nothing although we have the font:
//   "思源黑体 / Noto Sans SC"   two names with a separator
//   "**寒蝉锦书宋**"            pasted with symbols
//   "xiawu", "霞鹜xin xihei"    pinyin, or pinyin mixed with Chinese
//   "马善政和霞鹜漫黑"            two fonts at once
//   "草书", "zhuan shu"         a style, not a font name
// A search is tried in steps, and the first step that finds anything wins:
//   1. the whole query as one piece (symbols and spaces removed)
//   2. each word separately (a font must match every word)
//   3. split at 和 / 与 / 、 / , / "/" …: fonts matching any of the parts
//   4. weight words dropped ("寒蝉圆黑体 · 粗体", "思源黑体 Heavy"), and a
//      trailing 体 ("霞鹜文楷体" finds 霞鹜文楷)
import pinyinData from "../data/pinyin.json";
import { searchText, type FontEntry } from "./fonts";

const PY_FONTS = pinyinData.fonts as Record<string, string>;
const PY_CHARS = pinyinData.chars as Record<string, string>;

/** What a font is searched by: its names, designer, style words (text), and
 * the pinyin of its Chinese names (py). */
export type SearchKey = { text: string; py: string };

export const searchKeyOf = (font: FontEntry): SearchKey => ({ text: searchText(font), py: PY_FONTS[font.id] ?? "" });
export const pinyinOfId = (id: string) => PY_FONTS[id] ?? "";

// Style words people type → words in our font data that mean the same.
// (searchText already holds category names like 楷体 / 手写·书法, and tag words.)
const STYLES: Record<string, string[]> = {
  草书: ["草", "行书"], caoshu: ["草", "行书"],
  行书: ["行书", "行楷"], xingshu: ["行书", "行楷"],
  楷书: ["楷"], kaishu: ["楷"], kaiti: ["楷"],
  隶书: ["隶"], 隶: ["隶"], 隶体: ["隶"], lishu: ["隶"],
  篆书: ["篆"], 篆体: ["篆"], 篆: ["篆"], zhuanshu: ["篆"],
  魏碑: ["魏碑"], weibei: ["魏碑"],
  书法: ["毛笔", "书法"], shufa: ["毛笔", "书法"], 毛笔字: ["毛笔"],
  仿宋: ["仿宋"], 仿宋体: ["仿宋"], fangsong: ["仿宋"],
  宋体: ["宋"], songti: ["宋"], 明体: ["宋", "明"], 明朝体: ["宋", "明"],
  黑体: ["黑"], heiti: ["黑"],
  圆体: ["圆"], yuanti: ["圆"],
  手写体: ["手写"], shouxie: ["手写"],
  像素字: ["像素"], 点阵字: ["像素"],
  // Short or misspelt names of fonts we have (from searches that found nothing)
  金社: ["金字社"], 青松: ["清松"], 尚古: ["尙古"], 尚古黑体: ["尙古黑"], 尚古明体: ["尙古明"],
  思源柔黑: ["资源圆"], 源柔黑体: ["资源圆"],
};

const HAN = /[㐀-鿿豈-﫿]/;
const LATIN = /[a-z]/;

// Lower case, and drop everything that isn't a letter, digit or Chinese character
const clean = (s: string) => s.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "");

// "霞鹜xin" → "xiawuxin" (characters not in any font name stay as they are,
// so they can't match)
const toPinyin = (s: string) => [...s].map((c) => (HAN.test(c) ? PY_CHARS[c] ?? c : c)).join("");

function tokenMatches(key: SearchKey, tok: string): boolean {
  if (key.text.includes(tok)) return true;
  const style = STYLES[tok];
  if (style && style.some((w) => key.text.includes(w))) return true;
  // Pinyin only when the word has letters: pure Chinese is already matched
  // above, and comparing its pinyin would find look-alike sounds (霞 → 夏).
  if (LATIN.test(tok) && key.py && key.py.includes(toPinyin(tok))) return true;
  return false;
}

const allWords = (key: SearchKey, words: string[]) => words.every((w) => tokenMatches(key, w));

// Weight words: a whole word, or stuck to the end of a name ("思源黑体heavy")
const WEIGHT_WORD =
  /^(?:极细|特细|纤细|超细|细|细体|轻|轻体|常规|常规体|标准|正常|中等|中|中粗|半粗|粗|粗体|特粗|超粗|极粗|加粗|extra|ultra|semi|demi|thin|hairline|extralight|ultralight|light|regular|normal|book|medium|semibold|demibold|bold|extrabold|ultrabold|black|heavy|[1-9]00|w[1-9])$/;
const WEIGHT_END =
  /(?:极细|特细|细体|常规|中粗|半粗|粗体|特粗|超粗|极粗|加粗|thin|extralight|light|regular|medium|semibold|bold|extrabold|black|heavy)$/;

const dropWeight = (w: string) => {
  if (WEIGHT_WORD.test(w)) return "";
  const t = w.replace(WEIGHT_END, "");
  return t.length >= 2 ? t : w;
};

// The word, or the word without a trailing 体 ("霞鹜文楷体" → "霞鹜文楷")
const looseMatches = (key: SearchKey, w: string) =>
  tokenMatches(key, w) || (w.length > 2 && w.endsWith("体") && tokenMatches(key, w.slice(0, -1)));

const words = (q: string) => q.toLowerCase().split(/[^\p{L}\p{N}]+/u).filter(Boolean);
const parts = (q: string) => q.split(/[和与跟及、,，;；|/／+＋&]|\bvs\b|\bor\b/i).map((p) => p.trim()).filter(Boolean);

/** For each key, whether it matches the query; null when the query is empty
 * (nothing to filter by). */
export function findMatches(keys: SearchKey[], query: string): boolean[] | null {
  const whole = clean(query);
  if (!whole) return null;
  const tryRule = (test: (k: SearchKey) => boolean) => {
    const hits = keys.map(test);
    return hits.some(Boolean) ? hits : null;
  };
  const w = words(query);
  const p = parts(query);
  const loose = w.map(dropWeight).filter(Boolean);
  return (
    tryRule((k) => tokenMatches(k, whole)) ??
    (w.length > 1 ? tryRule((k) => allWords(k, w)) : null) ??
    (p.length > 1
      ? tryRule((k) => p.some((part) => tokenMatches(k, clean(part)) || allWords(k, words(part))))
      : null) ??
    (loose.length ? tryRule((k) => loose.every((x) => looseMatches(k, x))) : null) ??
    keys.map(() => false)
  );
}
