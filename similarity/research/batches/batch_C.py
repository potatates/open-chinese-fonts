import sys; sys.path.insert(0, "similarity/scripts")
from add_fonts import add, e, mk, q, commit, MAOKEN

# Batch C (Dec 2026). Archives are pre-downloaded into fonts-src/_zips/. No commit() here.
OFL = "https://openfontlicense.org"
GH = "https://github.com/"
REL = "/releases/download/"


def bt(repo, zipname, prefix, tag, weights):
    """ButTaiwan v2.100 .ttc zip; ttcIndex 1 = the TC face (0 TW, 2 JP, 3 PJP)."""
    url = f"{GH}ButTaiwan/{repo}{REL}v2.100/{zipname}"
    return {w: e(url, f"{prefix}TC-{s}.ttf", member=f"{prefix}-{s}.ttc", ttcIndex=1) for w, s in weights.items()}


# ---- ButTaiwan (But Ko) v2.100, TC face of each .ttc (no SC build exists) ----
add("gensen-rounded", "源泉圆体", "GenSenRounded", "rounded", [], "But Ko（ButTaiwan）", 2015, "OFL-1.1",
    GH + "ButTaiwan/gensen-font/blob/master/SIL_Open_Font_License_1.1.txt", GH + "ButTaiwan/gensen-font",
    bt("gensen-font", "GenSenRounded2-ttc.zip", "GenSenRounded2", "v2.100", {"300": "L", "400": "R", "700": "B"}),
    download=GH + "ButTaiwan/gensen-font/releases")
add("genseki-gothic", "源石黑体", "GenSekiGothic", "hei", [], "But Ko（ButTaiwan）", 2016, "OFL-1.1",
    GH + "ButTaiwan/genseki-font/blob/master/SIL_Open_Font_License_1.1.txt", GH + "ButTaiwan/genseki-font",
    bt("genseki-font", "GenSekiGothic2-ttc.zip", "GenSekiGothic2", "v2.100", {"300": "L", "400": "R", "700": "B"}),
    download=GH + "ButTaiwan/genseki-font/releases")
add("genryu-min", "源流明体", "GenRyuMin", "song", [], "But Ko（ButTaiwan）", 2017, "OFL-1.1",
    GH + "ButTaiwan/genryu-font/blob/master/SIL_Open_Font_License_1.1.txt", GH + "ButTaiwan/genryu-font",
    bt("genryu-font", "GenRyuMin2-ttc.zip", "GenRyuMin2", "v2.100", {"300": "L", "400": "R", "700": "B"}),
    download=GH + "ButTaiwan/genryu-font/releases")
add("genwan-min", "源云明体", "GenWanMin", "song", [], "But Ko（ButTaiwan）", 2017, "OFL-1.1",
    GH + "ButTaiwan/genwan-font/blob/master/SIL_Open_Font_License_1.1.txt", GH + "ButTaiwan/genwan-font",
    bt("genwan-font", "GenWanMin2-ttc.zip", "GenWanMin2", "v2.100", {"300": "L", "400": "R", "700": "SB"}),  # no Bold; SemiBold is the heaviest
    download=GH + "ButTaiwan/genwan-font/releases")
add("genki-min", "源起明体", "GenKiMin", "song", [], "But Ko（ButTaiwan）", 2024, "OFL-1.1",
    GH + "ButTaiwan/genyo-font/blob/master/SIL_Open_Font_License_1.1.txt", GH + "ButTaiwan/genyo-font",
    bt("genyo-font", "GenKiMin2-ttc.zip", "GenKiMin2", "v2.100", {"300": "L", "400": "R", "700": "B"}),
    download=GH + "ButTaiwan/genyo-font/releases")

# ---- 台北黑体 (猫啃网 zip, 中国港台 folder) ----
TPE = "https://oss.maoken.com/" + q("猫啃字体/中国港台/台北黑体_猫啃网.zip")
add("taipei-sans", "台北黑体", "Taipei Sans TC Beta", "hei", [], "翰字铸造（JT Foundry）", 2019, "OFL-1.1", OFL,
    "https://sites.google.com/view/jtfoundry/zh-tw/downloads",
    {w: e(TPE, f"TaipeiSansTCBeta-{s}.ttf", member=f"TaipeiSansTCBeta-{s}.ttf", headers=MAOKEN)
     for w, s in {"300": "Light", "400": "Regular", "700": "Bold"}.items()},
    download="https://www.maoken.com/freefonts/721.html")

# ---- 骨黑体 Skel Sans (variable; Vanilla W = weight axis only) ----
SKEL = GH + "pacpapapa/skel-sans" + REL + "v1.001/SkelSansVanillaW-VariableFont_wght.ttf"
add("skel-sans", "骨黑体", "Skel Sans", "hei", [], "pacpapapa", 2026, "OFL-1.1",
    SKEL.replace("SkelSansVanillaW-VariableFont_wght.ttf", "LICENSE.txt"), GH + "pacpapapa/skel-sans",
    {w: e(SKEL, f"SkelSansVanilla-{w}.ttf", instance={"wght": int(w)}) for w in ("300", "400", "700")},
    download=GH + "pacpapapa/skel-sans/releases", rfn=True)

# ---- 芫茜雅楷 Jyunsaikaai ----
JY = GH + "ItMarki/jyunsaikaai" + REL + "v0.3.1/"
add("jyunsaikaai", "芫茜雅楷", "Jyunsaikaai", "kai", ["handwriting"], "ItMarki", 2022, "OFL-1.1",
    GH + "ItMarki/jyunsaikaai", GH + "ItMarki/jyunsaikaai",
    {w: e(JY + f"JyunsaiKaai-{s}.ttf", f"JyunsaiKaai-{s}.ttf") for w, s in {"300": "Light", "400": "Regular", "700": "Bold"}.items()},
    download=GH + "ItMarki/jyunsaikaai/releases")

# ---- Tamcy / chiron-fonts (raw files from the release branch) ----
CH = "https://raw.githubusercontent.com/chiron-fonts/"
add("chiron-hei-hk", "昭源黑体", "Chiron Hei HK", "hei", [], "Tamcy", 2022, "OFL-1.1",
    GH + "chiron-fonts/chiron-hei-hk/blob/release/LICENSE.md", GH + "chiron-fonts/chiron-hei-hk",
    {w: e(CH + f"chiron-hei-hk/release/STATIC_TTF/ChironHeiHK-{s}.ttf", f"ChironHeiHK-{s}.ttf") for w, s in {"300": "L", "400": "R", "700": "B"}.items()})
add("chiron-sung-hk", "昭源宋体", "Chiron Sung HK", "song", [], "Tamcy", 2021, "OFL-1.1",
    GH + "chiron-fonts/chiron-sung-hk/blob/release/LICENSE.md", GH + "chiron-fonts/chiron-sung-hk",
    {w: e(CH + f"chiron-sung-hk/release/STATIC_TTF/ChironSungHK-{s}.ttf", f"ChironSungHK-{s}.ttf") for w, s in {"300": "L", "400": "R", "700": "B"}.items()})
add("chiron-goround-tc", "昭源环方", "Chiron GoRound TC", "rounded", [], "Tamcy", 2024, "OFL-1.1",
    GH + "chiron-fonts/chiron-go-round-tc/blob/release/LICENSE.md", GH + "chiron-fonts/chiron-go-round-tc",
    {w: e(CH + f"chiron-go-round-tc/release/STATIC_TTF/ChironGoRoundTC-{s}.ttf", f"ChironGoRoundTC-{s}.ttf") for w, s in {"300": "300L", "400": "400R", "700": "700B"}.items()})
ZEV = CH + "zev-hei-tc/master/VAR_TTF/ZevHeiTC-N-VF.ttf"
add("zev-hei-tc", "宙黑体", "Zev Hei TC", "hei", [], "Tamcy", 2026, "OFL-1.1",
    GH + "chiron-fonts/zev-hei-tc/blob/master/LICENSE.md", GH + "chiron-fonts/zev-hei-tc",
    {w: e(ZEV, f"ZevHeiTC-N-{w}.ttf", instance={"wght": int(w), "wdth": 100, "IDSP": 0}) for w in ("300", "400", "700")})  # RFN "Mona" ≠ our name

# ---- 秋空黑体 ChiuKong Gothic (MN = modern-stroke build, the one that suits simplified text) ----
CK = GH + "ChiuMing-Neko/ChiuKongGothic" + REL + "v.1.300/ChiuKongGothic-M.zip"
add("chiukong-gothic", "秋空黑体", "ChiuKong Gothic", "hei", [], "秋明（ChiuMing-Neko）", 2021, "OFL-1.1",
    GH + "ChiuMing-Neko/ChiuKongGothic/blob/main/LICENSE.txt", GH + "ChiuMing-Neko/ChiuKongGothic",
    {w: e(CK, f"ChiuKongGothic-M-{s}.otf", member=f"ChiuKongGothic-M-{s}.otf") for w, s in {"300": "Light", "400": "Regular", "700": "Bold"}.items()},
    download=GH + "ChiuMing-Neko/ChiuKongGothic/releases")

# ---- 花园明朝体 HanaMin A (official 20170904 zip via the IIJ OSDN mirror; dual Hanazono license / OFL) ----
add("hanamin", "花园明朝体", "HanaMin", "song", [], "GlyphWiki 项目（上地宏一）", 2009, "GlyphWiki",
    "https://glyphwiki.org/wiki/GlyphWiki:%E3%83%87%E3%83%BC%E3%82%BF%E3%83%BB%E8%A8%98%E4%BA%8B%E3%81%AE%E3%83%A9%E3%82%A4%E3%82%BB%E3%83%B3%E3%82%B9",
    "https://glyphwiki.org/wiki/GlyphWiki:%E8%8A%B1%E5%9C%92%E3%83%95%E3%82%A9%E3%83%B3%E3%83%88",
    {"400": e("https://ftp.iij.ad.jp/pub/osdn.jp/hanazono-font/68253/hanazono-20170904.zip", "HanaMinA.ttf", member="HanaMinA.ttf")},
    download="https://www.maoken.com/freefonts/112.html")

# ---- cjkFonts 全濑体 (official download from cjkfonts.io; "&f=.zip" only makes the URL end in .zip) ----
add("cjkfonts-allseto", "cjkFonts全濑体", "cjkFonts AllSeto", "handwriting", [], "cjkFonts", 2020, "OFL-1.1", OFL,
    "https://www.cjkfonts.io/blog/cjkfonts_allseto",
    {"400": e("https://cjkfonts.io/downloadfont?font_id=cjkfonts_001&v=1.11&f=.zip", "cjkFonts_allseto_v1.11.ttf",
              member="cjkFonts_allseto_v1.11.ttf", headers={"Referer": "https://cjkfonts.io/blog/cjkfonts_allseto"})},
    download="https://www.maoken.com/freefonts/5012.html")

# ---- 汉字拼音体 Hanzi Pinyin Font ----
add("hanzi-pinyin", "汉字拼音体", "Hanzi Pinyin Font", "hei", [], "parlr", 2017, "CC-BY-SA",
    GH + "parlr/hanzi-pinyin-font/blob/master/LICENSE", GH + "parlr/hanzi-pinyin-font",
    {"400": e("https://raw.githubusercontent.com/parlr/hanzi-pinyin-font/master/Hanzi-Pinyin-Font.top.ttf", "Hanzi-Pinyin-Font.top.ttf", repair=True)},
    tags=["pinyin"])

# ---- MYuppy GB (EPL-1.0; modified copy must drop the Monotype trademark name) ----
add("myuppy-gb", "MYuppy GB", "MYuppy GB", "display", ["hei"], "Monotype", 2000, "EPL-1.0",
    "https://www.eclipse.org/legal/epl-v10.html", GH + "OpenMandrivaAssociation/fonts-ttf-myuppy",
    {"400": e("https://raw.githubusercontent.com/OpenMandrivaAssociation/fonts-ttf-myuppy/master/myuppygb-medium.ttf", "myuppygb-medium.ttf")},
    foundry="Monotype", rfn=True)

# ---- WD-XL 滑油字 Lubrifont (SC build) ----
add("wd-xl-lubrifont", "WD-XL滑油字", "WD-XL Lubrifont SC", "display", [], "NightFurySL2001", 2021, "OFL-1.1",
    GH + "NightFurySL2001/WD-XL-font/blob/master/OFL.txt", GH + "NightFurySL2001/WD-XL-font",
    {"400": e(GH + "NightFurySL2001/WD-XL-font" + REL + "v2.100/WD-XLLubrifontSC-Regular.otf", "WD-XLLubrifontSC-Regular.otf")},
    download=GH + "NightFurySL2001/WD-XL-font/releases")

# ---- IBM Plex Sans SC (raw files at the @ibm/plex-sans-sc@1.1.0 tag commit; the release zip is 523 MB) ----
PLEX = "https://raw.githubusercontent.com/IBM/plex/222657a016f31e6d913ede88520de7dec84dc81b/packages/plex-sans-sc/fonts/complete/ttf/hinted/"
add("ibm-plex-sans-sc", "IBM Plex Sans SC", "IBM Plex Sans SC", "hei", [], "Mike Abbink, Bold Monday", 2024, "OFL-1.1",
    GH + "IBM/plex/blob/master/LICENSE.txt", GH + "IBM/plex",
    {w: e(PLEX + f"IBMPlexSansSC-{s}.ttf", f"IBMPlexSansSC-{s}.ttf") for w, s in {"300": "Light", "400": "Regular", "700": "Bold"}.items()},
    download=GH + "IBM/plex/releases/tag/%40ibm%2Fplex-sans-sc%401.1.0", foundry="IBM", rfn=True)

# ---- Droid Sans Fallback (AOSP) ----
add("droid-sans-fallback", "Droid Sans Fallback", "Droid Sans Fallback", "hei", [], "Ascender Corporation", 2008, "Apache-2.0",
    "https://www.apache.org/licenses/LICENSE-2.0", GH + "aosp-mirror/platform_frameworks_base/tree/master/data/fonts",
    {"400": e("https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/data/fonts/DroidSansFallbackFull.ttf", "DroidSansFallbackFull.ttf")},
    download="https://www.maoken.com/freefonts/2428.html", foundry="Google")

# ---- 巴贝斯通汉 BabelStone Han ----
add("babelstone-han", "巴贝斯通汉", "BabelStone Han", "song", [], "Andrew West", 2009, "Arphic-1999",
    "http://ftp.gnu.org/non-gnu/chinese-fonts-truetype/LICENSE", "https://www.babelstone.co.uk/Fonts/Han.html",
    {"400": e("https://www.babelstone.co.uk/Fonts/Download/BabelStoneHan.zip", "BabelStoneHan.ttf", member="BabelStoneHan.ttf")},
    rfn=True)

# ---- NNV 令书 (Lệnh Nôm) ----
add("nnv-lenh-nom", "NNV令书", "NNV Lenh Nom", "handwriting", [], "Nôm Na Việt（nomnaviet）", 2026, "OFL-1.1",
    GH + "nomnaviet/nnv-fonts", GH + "nomnaviet/nnv-fonts",
    {"400": e(GH + "nomnaviet/nnv-fonts" + REL + "v9/nnv-fonts-ttf.zip", "NNVLenhNom.ttf", member="NNVLenhNom.ttf")},
    download=GH + "nomnaviet/nnv-fonts/releases", tags=["brush"])

# ---- Terrarum Sans Bitmap ----
add("terrarum-sans-bitmap", "Terrarum Sans Bitmap", "Terrarum Sans Bitmap", "display", ["hei"], "CuriousTorvald", 2017, "OFL-1.1",
    GH + "curioustorvald/Terrarum-sans-bitmap/blob/master/LICENSE.md", GH + "curioustorvald/Terrarum-sans-bitmap",
    {"400": e(GH + "curioustorvald/Terrarum-sans-bitmap" + REL + "v1.16.2/TerrarumSansBitmap.otf", "TerrarumSansBitmap.otf")},
    download=GH + "curioustorvald/Terrarum-sans-bitmap/releases", tags=["pixel"], rfn=True)

# ---- Cascadia Next SC (variable) ----
CAS = GH + "microsoft/cascadia-code" + REL + "cascadia-next/CascadiaNextSC.wght.ttf"
add("cascadia-next-sc", "Cascadia Next SC", "Cascadia Next SC", "hei", [], "Aaron Bell", 2024, "OFL-1.1",
    GH + "microsoft/cascadia-code/blob/main/LICENSE", GH + "microsoft/cascadia-code",
    {w: e(CAS, f"CascadiaNextSC-{w}.ttf", instance={"wght": int(w)}) for w in ("300", "400", "700")},
    download=GH + "microsoft/cascadia-code/releases/tag/cascadia-next", foundry="Microsoft")

# ---- 桦源黑体 Huayuan Gothic ----
HY = GH + "lapomme/huayuan" + REL + "v0.014/"
add("huayuan-gothic", "桦源黑体", "Huayuan Gothic", "hei", [], "lapomme", 2020, "OFL-1.1",
    GH + "lapomme/huayuan/blob/main/LICENCE.txt", GH + "lapomme/huayuan",
    {"400": e(HY + "Huayuan.Gothic.Regular.ttf", "Huayuan.Gothic.Regular.ttf"),
     "700": e(HY + "Huayuan.Gothic.Bold.ttf", "Huayuan.Gothic.Bold.ttf")},
    download=GH + "lapomme/huayuan/releases", rfn=True)

# ---- 狮尾飞腿黑体 Swei Dart Leg Sans (CJK SC raw files, like swei-dart-sans) ----
SDL = "https://raw.githubusercontent.com/max32002/swei-dart-leg/master/CJK%20SC/"
add("swei-dart-leg", "狮尾飞腿黑体", "Swei Dart Leg Sans", "hei", [], "max32002（姚俊宇）", 2020, "OFL-1.1",
    GH + "max32002/swei-dart-leg/blob/master/SIL_Open_Font_License_1.1.txt", GH + "max32002/swei-dart-leg",
    {w: e(SDL + f"SweiDartLegCJKsc-{s}.ttf", f"SweiDartLegCJKsc-{s}.ttf") for w, s in {"300": "Light", "400": "Regular", "700": "Bold"}.items()})

# no commit() — the main session runs all batches together
