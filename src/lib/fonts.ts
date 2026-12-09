// Types and shared helpers for the font catalog.
// The data itself lives in src/data/fonts.json — edit that file to add fonts.
import data from "../data/fonts.json";
import aliasData from "../data/aliases.json";

export type Category = "song" | "hei" | "kai" | "handwriting" | "rounded" | "display";

export type Webfont =
  // Google Fonts: we build the CSS URL ourselves (see fontLoader.ts)
  | { provider: "google"; family: string }
  // Any other pre-sliced webfont: one stylesheet URL per weight. If a weight's
  // stylesheet uses a different family name (e.g. "Yozai Light"), give
  // { href, family } instead of just the URL.
  | { provider: "css"; family: string; css: Record<string, string | { href: string; family: string }> };

export interface Variant {
  type: string;
  zh: string;
  sample?: string;
  webfont?: Webfont;
}

export interface FontEntry {
  id: string;
  /** zhHant: the name in traditional characters, when it differs (many people search that way) */
  name: { zh: string; en: string; zhHant?: string };
  category: Category; // main category
  alsoIn?: Category[]; // other categories it fits (e.g. 悠哉 is 圆体 and 手写)
  tags: string[];
  weights: number[];
  // Other versions of the family (e.g. a monospace cut). If the variant has
  // its own webfont, its tag can preview it. `sample` is shown instead of the
  // font's name when the name alone wouldn't show the difference.
  variants: Variant[];
  designer: string;
  foundry: string | null;
  year: number | null;
  license: { id: string; url: string };
  source: { homepage: string; download: string };
  webfont: Webfont;
}

export const fonts = data as FontEntry[];

export const CATEGORIES: { id: Category; zh: string }[] = [
  { id: "song", zh: "宋体" },
  { id: "hei", zh: "黑体" },
  { id: "kai", zh: "楷体" },
  { id: "handwriting", zh: "手写·书法" },
  { id: "rounded", zh: "圆体" },
  { id: "display", zh: "创意" },
];

export const categoryName = (id: Category) =>
  CATEGORIES.find((c) => c.id === id)?.zh ?? id;

/** All categories a font belongs to, main one first. */
export const categoriesOf = (font: FontEntry): Category[] => [font.category, ...(font.alsoIn ?? [])];

/** e.g. "圆体 · 手写·书法" */
export const categoryLabel = (font: FontEntry) => categoriesOf(font).map(categoryName).join(" / ");

export const WEIGHT_NAMES: Record<number, string> = {
  100: "极细", 200: "特细", 300: "细体", 400: "常规", 500: "中等",
  600: "半粗", 700: "粗体", 800: "特粗", 900: "极粗",
};

// The weight filter groups the nine CSS weights into five buckets.
// "prefer" is the weight a card switches to when that bucket is selected,
// so choosing 粗 actually shows you the bold version of each font.
export const WEIGHT_BUCKETS = [
  { id: "light", zh: "细", weights: [100, 200, 300], prefer: [300, 200, 100] },
  { id: "regular", zh: "常规", weights: [400], prefer: [400] },
  { id: "medium", zh: "中粗", weights: [500, 600], prefer: [500, 600] },
  { id: "bold", zh: "粗", weights: [700], prefer: [700] },
  { id: "heavy", zh: "特粗", weights: [800, 900], prefer: [900, 800] },
] as const;

export type WeightBucketId = (typeof WEIGHT_BUCKETS)[number]["id"];

/** The weight a font is shown in: its best match for the bucket, else Regular (or closest). */
export function displayWeight(weights: number[], bucket?: WeightBucketId | null): number {
  const b = WEIGHT_BUCKETS.find((x) => x.id === bucket);
  const match = b?.prefer.find((w) => weights.includes(w));
  if (match) return match;
  return [...weights].sort((a, b) => Math.abs(a - 400) - Math.abs(b - 400))[0];
}

export function hasWeightIn(weights: number[], bucket: WeightBucketId): boolean {
  const b = WEIGHT_BUCKETS.find((x) => x.id === bucket)!;
  return weights.some((w) => (b.weights as readonly number[]).includes(w));
}

/** What to load for a font, or for one of its variants (e.g. WenKai Mono). */
export function fontSource(font: FontEntry, variant?: Variant): Pick<FontEntry, "id" | "webfont"> {
  return variant?.webfont ? { id: `${font.id}-${variant.type}`, webfont: variant.webfont } : font;
}

// Plain-language summaries shown next to each license.
// commercial: the short answer to "能商用吗？" shown at the top of each font page
export const LICENSES: Record<string, { name: string; summary: string; commercial: string }> = {
  "OFL-1.1": {
    name: "SIL Open Font License 1.1",
    summary: "可免费商用，可嵌入网页与软件；不可单独售卖字体文件。",
    commercial: "可以，免费商用",
  },
  "Apache-2.0": {
    name: "Apache License 2.0",
    summary: "开源授权，可免费商用、修改与再发布；须保留版权与授权声明。",
    commercial: "可以，免费商用",
  },
  "Arphic-1999": {
    name: "Arphic Public License",
    summary: "文鼎公众授权：可免费使用、修改与再发布；不可对字体本身收费。",
    commercial: "可以免费使用（含商用），但不能对字体本身收费",
  },
  "GPL-FE": {
    name: "GNU GPL（附字体例外条款）",
    summary: "开源授权：可免费使用、修改与再发布；嵌入文档或网页不会让你的内容受 GPL 约束。",
    commercial: "可以，免费商用",
  },
  IPA: {
    name: "IPA Font License 1.0",
    summary: "开源授权，可免费使用与再发布；修改后须以不同名称发布。",
    commercial: "可以，免费商用；修改字体后须改名发布",
  },
  MIT: {
    name: "MIT License",
    summary: "开源授权，可免费商用、修改与再发布；须保留版权与授权声明。",
    commercial: "可以，免费商用",
  },
  Tsanger: {
    name: "仓耳字库免费商用授权声明",
    summary: "可免费商用，可嵌入、修改与再分发；不可单独售卖字体，再分发时须附上本授权。",
    commercial: "可以，免费商用",
  },
  "Author-Free": {
    name: "作者声明（免费商用）",
    summary: "作者声明可免费使用，包括商用。不是标准开源协议，商用前请阅读原声明。",
    commercial: "作者声明可免费商用；不是标准开源协议，商用前建议读一遍原声明",
  },
  GlyphWiki: {
    name: "GlyphWiki 授权",
    summary: "可自由使用、复制、修改与再发布，包括商用。",
    commercial: "可以，免费商用",
  },
  GPL: {
    name: "GNU GPL",
    summary: "开源授权：可免费使用、修改与再发布；修改后的字体须同样以 GPL 发布。",
    commercial: "可以，免费商用；修改字体后须同样以 GPL 发布",
  },
  "CC0-1.0": {
    name: "CC0 1.0（公有领域贡献）",
    summary: "作者放弃全部权利：可免费使用、修改与再发布，包括商用，无需署名。",
    commercial: "可以，免费商用",
  },
  WTFPL: {
    name: "WTFPL（随意公共许可证）",
    summary: "作者放弃一切限制：可随意使用、修改与再发布，包括商用。",
    commercial: "可以，免费商用",
  },
  "EPL-1.0": {
    name: "Eclipse Public License 1.0",
    summary: "开源授权：可免费使用、修改与再发布，包括商用；修改后不得沿用原商标名称。",
    commercial: "可以，免费商用",
  },
  "CC-BY-SA": {
    name: "CC BY-SA（署名—相同方式共享）",
    summary: "可免费使用、修改与再发布，包括商用；须署名，改作须以相同协议发布。",
    commercial: "可以，免费商用；须署名",
  },
  "TW-OGDL": {
    name: "台湾政府资料开放授权",
    summary: "政府开放资料：可免费使用、修改与再发布，包括商用；须注明来源。",
    commercial: "可以，免费商用；须注明来源",
  },
  X11: {
    name: "X11 License（附字体嵌入例外）",
    summary: "开源授权，可免费商用、修改与再发布；须保留版权声明。",
    commercial: "可以，免费商用",
  },
  "SHL-Open": {
    name: "上海图书馆开放声明",
    summary: "版权归上海图书馆所有，不对使用权作特殊规定，希望广泛用于非盈利用途。商用前请阅读原声明。",
    commercial: "授权未明确允许商用，主要希望用于非盈利用途；商用前请阅读原声明",
  },
};

/** Everything a name search can match, lower-cased, spaces removed
 *  (so "wenkai" finds "LXGW WenKai" and "思源" finds 思源黑体). */
// Tags in Chinese too, so searching 可爱 or 毛笔 finds them
const TAG_WORDS: Record<string, string> = { pixel: "像素 点阵", brush: "毛笔 书法", cute: "可爱", slanted: "斜体", pinyin: "拼音", fangsong: "仿宋" };

/** Fonts that draw above the line their own metrics declare (found with
 * similarity/scripts/specimens.py's ink check): they need room on top, or
 * boxes that clip their overflow cut them off. */
const TALL = new Set(["quanheng-duliang"]);

/** How much extra room above a font needs: pinyin fonts print the pinyin over
 * each character; tall fonts just overshoot. Used as data-room="…" (global.css). */
export const roomAbove = (font: FontEntry): "pinyin" | "tall" | undefined =>
  font.tags.includes("pinyin") ? "pinyin" : TALL.has(font.id) ? "tall" : undefined;

/** Other names people search for (src/data/aliases.json), e.g. 钟齐志莽行书 */
const aliases = aliasData as Record<string, string[] | string>; // "_note" is a string
export const aliasesOf = (font: FontEntry): string[] => {
  const a = aliases[font.id];
  return Array.isArray(a) ? a : [];
};

export function searchText(font: FontEntry): string {
  return [font.name.zh, font.name.en, font.name.zhHant ?? "", ...aliasesOf(font), font.designer, font.foundry ?? "", categoryLabel(font), ...font.tags, ...font.tags.map((t) => TAG_WORDS[t] ?? "")]
    .join("|")
    .toLowerCase()
    .replace(/\s+/g, "");
}

