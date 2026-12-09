"""Batch A (Dec 2026 round): fonts from similarity/research/accept_table.md that have a
non-猫啃网 source (GitHub / Codeberg / npm @fontpkg mirror). Archives are pre-downloaded
into fonts-src/_zips/. No commit() here: the main session runs all batches together."""
import sys; sys.path.insert(0, "similarity/scripts")
from add_fonts import add, e, mk, q, commit, MAOKEN

GH = "https://github.com/"
REL = lambda repo, tag, name: f"{GH}{repo}/releases/download/{tag}/{name}"
UNPKG = "https://unpkg.com/@fontpkg/"
PLIX = "https://raw.githubusercontent.com/cathree3/Plix/main/"
PLIX_THIN = PLIX + q("Plix改名「普利世」升級v1.2（細的部分）.zip")
PLIX_BOLD = PLIX + q("Plix改名「普利世」升級v1.2（粗的部分）.zip")

# ---- handwriting / kai -------------------------------------------------------------
r = "kim-wing/liansheng-lingguangti"
add("liansheng-lingguangti", "莲生灵光体", "Liansheng Lingguangti", "handwriting", [], "kimwing", 2026,
    "Arphic-1999", f"{GH}{r}/blob/main/LICENSE", f"{GH}{r}",
    {"400": e(REL(r, "v2.2.14", "LianshengLingguangti-2.2.14.zip"), "liansheng-lingguangti-400.ttf",
              member="LianshengLingguangti-2.2.14-Variable.ttf", instance={"wght": 400})},
    download=f"{GH}{r}/releases")

r = "lxfly2000/Acy-Font"
add("acy", "Acy手写体", "Acy", "handwriting", [], "lxfly2000", 2018, "OFL-1.1", f"{GH}{r}/blob/master/LICENSE.TXT", f"{GH}{r}",
    {w: e(REL(r, "1.6", "Acy-Font.7z"), f"acy-{w}.otf", member=m)
     for w, m in (("400", "Acy-Regular.otf"), ("500", "Acy-Medium.otf"), ("700", "Acy-Bold.otf"))},
    download=f"{GH}{r}/releases", rfn=True)  # RFN "Acy"

r = "Warren2060/ChillCalligraphy"
add("chill-longcang-kai", "寒蝉龙藏楷书", "Chill LongCang Kai", "handwriting", ["kai"], "寒蝉字型（ChillType）", 2023,
    "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "LongCangv3.52", "ChillLongCangKai_v3.520.zip"), f"chill-longcang-kai-{w}.otf", member=m)
     for w, m in (("400", "ChillLongCangKai_Regular.otf"), ("500", "ChillLongCangKai_Medium.otf"), ("700", "ChillLongCangKai_Bold.otf"))},
    download=f"{GH}{r}/releases", tags=["brush"], foundry="寒蝉字型")

r = "Warren2060/ChillMovableType"
add("chill-huo-fangkai", "寒蝉活仿楷", "Chill HuoFangKai", "kai", [], "寒蝉字型（ChillType）", 2024,
    "OFL-1.1", f"{GH}{r}/blob/main/LICENSE", f"{GH}{r}",
    {"400": e(REL(r, "HuoFangKaiv1.00", "ChillHuoFangKai_F.zip"), "chill-huo-fangkai-400.otf", member="ChillHuoFangKai_F_Regular.otf")},
    download=f"{GH}{r}/releases", foundry="寒蝉字型", rfn=True)  # RFN 'ChillMovableType' (family-wide, as other chill-huo-*)

r = "ChisugaMaeka/Chisuga-Shotai"
add("chisuga-shotai", "千菅書体", "Chisuga Shotai", "kai", [], "ChisugaMaeka", 2025, "OFL-1.1", f"{GH}{r}/blob/main/OFL.txt", f"{GH}{r}",
    {"400": e(REL(r, "v0.2.12", "ChisugaShotai_Regular0.2.12.1.ttf"), "chisuga-shotai-400.ttf")},
    download=f"{GH}{r}/releases")

# ---- song ---------------------------------------------------------------------------
r = "Hulenkius/sotyr"
add("sotyr-fangsong", "仲春仿宋", "Sotyr Fangsong", "song", [], "Hulenkius", 2025, "OFL-1.1", f"{GH}{r}/blob/main/OFL.txt", f"{GH}{r}",
    {"400": e(f"https://raw.githubusercontent.com/{r}/main/fonts/SotyrFangsong-Regular.ttf", "sotyr-fangsong-400.ttf")},
    tags=["fangsong"])

r = "MY1L/HanItalic"
add("src-ming", "源意明体", "SrcMing", "song", [], "綿雲飴里（MY1L）", 2021, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "SrcMing", "SrcMing-VF.2.03.ttf"), f"src-ming-{w}.ttf", instance={"wght": int(w)}) for w in ("300", "400", "700")},
    download=f"{GH}{r}/releases")

r = "Hansha2011/NanoQyoanDaSong"
add("nano-quan-dasong", "纳米全大宋", "NanoQyongDaSong", "song", [], "寒沙", 2025, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "v2.1", "1.ttf"), "nano-quan-dasong-400.ttf")},
    download=f"{GH}{r}/releases")

r = "Hansha2011/NanoOldSong"
add("nano-old-song", "纳米老宋", "NanoOldSong", "song", [], "寒沙", 2024, "Author-Free", f"{GH}{r}#字体授权", f"{GH}{r}",
    {"400": e(REL(r, "v1.3", "NanoOldSongA-Regular.ttf"), "nano-old-song-400.ttf")},
    download=f"{GH}{r}/releases", rfn=True)  # 汇文明朝 terms + reserved names 纳米老宋 / NanoOldSong

r = "buwuzhengyedexiaoji/USMCCyuanjiantecu"
add("usmcc-yuanjian-tecu", "USMCC源简特粗体", "USMCC Yuanjiantecu", "song", ["display"], "USMCC组织", 2025, "OFL-1.1",
    f"{GH}{r}/blob/main/OFL.txt", f"{GH}{r}",
    {"400": e(REL(r, "USMCC", "USMCCyuanjiantecu.otf"), "usmcc-yuanjian-tecu-400.otf")},
    download=f"{GH}{r}/releases")

add("daigo-minteu", "醍醐书体", "Daigo Minteu A", "song", [], "字体维基网友（GlyphWiki）", 2014, "GlyphWiki",
    "http://zhs.glyphwiki.org/wiki/GlyphWiki:%e8%91%97%e4%bd%9c%e6%9d%83%e4%b8%8e%e8%ae%b8%e5%8f%af%e5%8d%8f%e8%ae%ae",
    "https://www.maoken.com/freefonts/4518.html",
    {"400": e(UNPKG + "daigo-minteu-a@20180304.0.0/DaigoMinteuA.ttf", "daigo-minteu-400.ttf")})

add("trw-ud-mincho", "TRW UD明朝", "TRW UD Mincho", "song", [], "特里王", 2024, "OFL-1.1", "https://openfontlicense.org",
    "https://www.maoken.com/freefonts/24466.html",
    {"400": e(UNPKG + "trw-ud-mincho@1.50.0/TRWUDMincho-Regular.ttf", "trw-ud-mincho-400.ttf")})

r = "MEE-Developers/Mizuki-Ming"
add("mizuki-ming", "水木明体", "Mizuki Ming", "song", [], "岛田水木", 2024, "IPA", f"{GH}{r}/blob/main/LICENSE.md", f"{GH}{r}",
    {"400": e(REL(r, "12.401", "MizukiMing-Regular.ttf"), "mizuki-ming-400.ttf")},
    download=f"{GH}{r}/releases", rfn=True)

# ---- hei ----------------------------------------------------------------------------
r = "Losketch/LorchinSans"
add("lorchin-sans", "落尘无衬", "Lorchin Sans P0", "hei", [], "Losketch", 2024, "WTFPL", f"{GH}{r}/blob/main/LICENSE", f"{GH}{r}",
    {"400": e(REL(r, "V2.500", "LorchinSansP0.ttf"), "lorchin-sans-400.ttf")},
    download=f"{GH}{r}/releases")

r = "MY1L/Monu"
add("monu-titl", "典迹题幕", "Monu Titl", "hei", ["display"], "綿雲飴里（MY1L）", 2024, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "Titl", n), f"monu-titl-{w}.ttf")
     for w, n in (("400", "MonuTitl-0.96Cond.ttf"), ("500", "MonuTitl-0.96CnMd.ttf"), ("700", "MonuTitl-0.96CnBd.ttf"))},
    download=f"{GH}{r}/releases/tag/Titl")

r = "MY1L/HanItalic"
add("sthginkra", "舟方日明体", "Sthginkra", "hei", [], "綿雲飴里（MY1L）", 2020, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "v9.1.4.3", "Sthginkra.otf"), "sthginkra-400.otf")},
    download=f"{GH}{r}/releases")

r = "HowsenLiu/HowsenLiuFangrun"
add("howsenliu-fangrun", "柳皓升方润黑体", "HowsenLiu Fangrun", "hei", [], "柳皓升", 2026, "OFL-1.1",
    f"{GH}{r}/releases/download/v2.000/LICENSE-OFL-1.1.txt", f"{GH}{r}",
    {w: e(REL(r, "v2.000", "HowsenLiuFangrun-Static-TTF.zip"), f"howsenliu-fangrun-{w}.ttf", member=f"HowsenLiuFangrun-{n}.ttf")
     for w, n in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r}/releases", rfn=True)  # RFN HowsenLiu Fangrun / 柳皓升方润黑体 / 方润黑体 / Fangrun

r = "howlingFounts/EqHiSans"
add("howl-eqhi-sans", "嗷呜等高体", "Howling EqHi Sans", "hei", [], "嗷呜风字（howlingFounts）", 2026, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "v1.2.0", "HowlingEqHiSans-Variable.zip"), f"howl-eqhi-sans-{w}.ttf", member="HowlingEqHiSans[wght,wdth].ttf",
          instance={"wght": int(w), "wdth": 100}) for w in ("300", "400", "700")},
    download=f"{GH}{r}/releases")  # inherited RFN 'WenYuan Sans'/'文渊黑体' not in this font's name

r = "Warren2060/ChillMovableType"
add("chill-huo-gothic", "寒蝉活黑体", "Chill HuoGothic", "hei", [], "寒蝉字型（ChillType）", 2024,
    "OFL-1.1", f"{GH}{r}/blob/main/LICENSE", f"{GH}{r}",
    {"700": e(REL(r, "HuoGothicv0.100", "ChillHuoGothic_F.zip"), "chill-huo-gothic-700.otf", member="ChillHuoGothic_F_Bold.otf")},
    download=f"{GH}{r}/releases", foundry="寒蝉字型", rfn=True)  # RFN 'ChillMovableType'; release has Bold + Condensed Bold only

add("plix", "Plix普利世", "Plix", "hei", [], "虎卅泓", 2024, "OFL-1.1", "https://github.com/cathree3/Plix/blob/main/LICENSE.txt",
    "https://github.com/cathree3/Plix",
    {"300": e(PLIX_THIN, "plix-300.otf", member="Plix-light-v1.2.otf"),
     "400": e(PLIX_THIN, "plix-400.otf", member="Plix-regular-v1.2.otf"),
     "700": e(PLIX_BOLD, "plix-700.otf", member="Plix-bold-v1.2.otf")})  # upstream RFN "Plex" not in name

r = "MEE-Developers/Mizuki-Gothic"
add("mizuki-gothic", "水木黑体", "Mizuki Gothic", "hei", [], "岛田水木", 2024, "IPA", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "1.002", "MizukiGothic-Regular.ttf"), "mizuki-gothic-400.ttf")},
    download=f"{GH}{r}/releases", rfn=True)

# ---- display ------------------------------------------------------------------------
r = "miorning/miorning-goupahei"
add("miorning-goupa-hei", "喵咛狗爬黑", "Miorning Goupa Hei", "display", ["hei"], "喵咛（MIORNING）", 2026, "OFL-1.1",
    f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "v1.1.0", "MiorningGoupaHei-v1.1.0-install.zip"), "miorning-goupa-hei-400.ttf",
              member="MiorningGoupaHei-Complete.ttc", ttcIndex=0)},
    download=f"{GH}{r}/releases", tags=["cute"])

# pixel
r = "yzdnn/ConcisePixel-10"
add("concise-pixel-10", "精简像素体 10", "ConcisePixel 10", "display", ["hei"], "yzdnn", 2026, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "v1.0.1", "ConcisePixel-10-Regular.ttf"), "concise-pixel-10-400.ttf")},
    download=f"{GH}{r}/releases", tags=["pixel"], rfn=True)  # RFN 精简像素体 10 / ConcisePixel 10

r = "yzdnn/RenOuFangSong-16"
add("renou-fangsong-16", "人偶仿宋 16", "RenOuFangSong 16", "display", ["song"], "yzdnn", 2025, "OFL-1.1", f"{GH}{r}/blob/main/OFL.txt", f"{GH}{r}",
    {"400": e(REL(r, "v1.1.2", "RenOuFangSong-16.ttf"), "renou-fangsong-16-400.ttf")},
    download=f"{GH}{r}/releases", tags=["pixel", "fangsong"])

r = "DWNfonts/CLFN"
add("clfn-16x", "粗柳坊新16x", "CLFN 16x", "display", ["song"], "diaowinner（DWNfonts）", 2024, "CC-BY-SA", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "2.1", "c16xcnr.ttf"), "clfn-16x-400.ttf"),
     "700": e(REL(r, "2.1", "c16xcnb.ttf"), "clfn-16x-700.ttf")},
    download=f"{GH}{r}/releases", tags=["pixel"])

add("chusung", "粗宋", "Chusung 16", "display", ["song"], "diaowinner（DWNfonts）", 2021, "CC-BY-SA",
    "https://int10h.org/oldschool-pc-fonts/readme/#legal_stuff", "https://diaowinner.itch.io/chusung",
    {"400": e(UNPKG + "chusung@210529.0.0/Chusung-210529.ttf", "chusung-400.ttf")}, tags=["pixel"])

# no commit()
