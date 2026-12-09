"""Batch B (Dec 2026 round): GuiWonder / Source-Han derivatives, Nowar (有爱) family, xixi,
鼎猎, 宅在家, 新愚公, 江城黑体, 风楷 and a few GitHub kai/mono fonts.
Archives are pre-downloaded into fonts-src/_zips/. No commit() here: the main session runs
all batches together."""
import sys; sys.path.insert(0, "similarity/scripts")
from add_fonts import add, e, mk, q, commit, MAOKEN

GH = "https://github.com/"
REL = lambda repo, tag, name: f"{GH}{repo}/releases/download/{tag}/{name}"
OFL = "https://openfontlicense.org"
ARPHIC = "https://www.freedesktop.org/wiki/Arphic_Public_License/"
IPA = "https://opensource.org/license/ipafont-html"
MKP = lambda i: f"https://www.maoken.com/freefonts/{i}.html"
OSS = "https://oss.maoken.com/" + q("猫啃字体/中国港台/")  # Taiwan folder (mk() is the 中国大陆 one)
tw = lambda zipname, member, file: e(OSS + q(zipname), file, member=member, headers=MAOKEN)

# ---- song -----------------------------------------------------------------------
r = "GuiWonder/LanternMing"
add("lantern-ming", "上元明朝", "LanternMing", "song", [], "GuiWonder", 2023, "GlyphWiki", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "1.04", "LanternMing.zip"), "LanternMingA.ttf", member="LanternMingA.ttf")},
    download=f"{GH}{r}/releases")

r = "GuiWonder/HuayingMincho"
add("huaying-mincho", "华英明朝", "Huaying Mincho", "song", [], "GuiWonder", 2022, "IPA", IPA, f"{GH}{r}",
    {"400": e(REL(r, "1.017", "HuayingMincho.7z"), "HuayingMinchoClassic.ttf", member="HuayingMinchoClassic.ttf")},
    download=f"{GH}{r}/releases", rfn=True)  # IPA: rename inside our copy; 傳承體 (Classic) is the main style

r = "Pal3love/dream-han-cjk"
DH = "dream-3.03-sans-2.005-serif-2.003"
add("dream-han-serif", "梦源宋体", "Dream Han Serif", "song", [], "梦回琼华（Pal3love）", 2022, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, DH, "DreamHanSerifCN.zip"), f"DreamHanSerifCN-{m}.ttf", member=f"DreamHanSerifCN-{m}.ttf")
     for w, m in (("300", "W3"), ("400", "W7"), ("700", "W19"))},  # W3=300, W7=400, W19=700 by usWeightClass
    download=f"{GH}{r}/releases")

add("xinyugong-ziyou-song", "新愚公自由宋", "XinYuGong ZiYou Song", "song", [], "新愚公", 2020, "OFL-1.1", OFL, MKP(7628),
    {w: mk("新愚公自由宋1.10_猫啃网.zip", f"新愚公自由宋-{m}.ttf", f"xinyugong-ziyou-song-{w}.ttf")
     for w, m in (("300", "L"), ("400", "R"), ("700", "B"))})

# ---- hei --------------------------------------------------------------------------
add("dream-han-sans", "梦源黑体", "Dream Han Sans", "hei", [], "梦回琼华（Pal3love）", 2022, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, DH, "DreamHanSansCN.zip"), f"DreamHanSansCN-{m}.ttf", member=f"DreamHanSansCN-{m}.ttf")
     for w, m in (("300", "W4"), ("400", "W8"), ("700", "W20"))},  # W4=312, W8=398, W20=693
    download=f"{GH}{r}/releases")

r = "JudouEco/JudouSans"
add("judou-sans", "句读黑体", "Judou Sans", "hei", [], "句读生态（JudouEco）", 2022, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "v3.0.0", "JudouSans-TTF-Hans-Unhinted.zip"), f"JudouSansHans-{m}.ttf", member=f"JudouSansHans-{m}.ttf")
     for w, m in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r}/releases")

r = "GuiWonder/Shanggu"
add("shanggu-mono", "尙古等宽", "Shanggu Mono", "hei", [], "GuiWonder", 2022, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "1.028", "ShangguMonoTTFs.7z"), f"ShangguMonoSC-{m}.ttf", member=f"ShangguMonoSC-{m}.ttf")
     for w, m in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r}/releases")

r2 = "be5invis/Sarasa-Gothic"
add("sarasa-gothic", "更纱黑体", "Sarasa Gothic", "hei", [], "Belleve Invis", 2018, "OFL-1.1", f"{GH}{r2}", f"{GH}{r2}",
    {w: e(REL(r2, "v1.0.44", "SarasaGothicSC-TTF-Unhinted-1.0.44.7z"), f"SarasaGothicSC-{m}.ttf", member=f"SarasaGothicSC-{m}.ttf")
     for w, m in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r2}/releases")

r2 = "milky-han/mhm"
add("milky-han-mono", "星汉等宽", "Milky Han Mono", "hei", [], "Milky Han", 2020, "OFL-1.1", f"{GH}{r2}", f"{GH}{r2}",
    {w: e(REL(r2, "v0.1.1", "milky-cn-minimal-0.1.1.7z"), f"milky-mono-cn-{m}.ttf", member=f"ttf/milky-mono-cn-{m}.ttf")
     for w, m in (("400", "regular"), ("700", "bold"))},
    download=f"{GH}{r2}/releases")

add("jiangcheng-hei", "江城黑体", "JiangCheng HeiTi", "hei", [], "刘鹏", 2020, "OFL-1.1", OFL, MKP(5275),
    {w: mk("江城黑体2.1_猫啃网.zip", f"江城黑体 {w}W.ttf", f"jiangcheng-hei-{w}.ttf") for w in ("300", "400", "700")})

# Nowar (有爱) fonts ship as World of Warcraft font packs: every file in a pack is the same
# design in a different width/punctuation setup. We take the normal-width Mainland-China file.
# RFN "Nowar", "有爱", "有愛" → rfn=True.
NW = "nowar-fonts/"
add("nowar-sans", "有爱黑体", "Nowar Sans", "hei", [], "Cyano Hao", 2019, "OFL-1.1", f"{GH}{NW}Nowar-Sans", f"{GH}{NW}Nowar-Sans",
    {w: e(REL(NW + "Nowar-Sans", "v1.0.1", f"NowarSans-Bliz-{w}-1.0.1.7z"), f"nowar-sans-{w}.ttf", member="2002.ttf")
     for w in ("300", "400", "700")},  # 2002.ttf = "Nowar Sans CN UI" (normal width)
    download=f"{GH}{NW}Nowar-Sans/releases", rfn=True)

add("nowar-neo-sans", "有爱新黑", "Nowar Neo Sans", "hei", [], "Cyano Hao", 2020, "OFL-1.1", f"{GH}{NW}Nowar-Neo-Sans", f"{GH}{NW}Nowar-Neo-Sans",
    {w: e(REL(NW + "Nowar-Neo-Sans", "v0.8.0", f"NowarNeoSans-Bliz-{w}-0.8.0.7z"), f"nowar-neo-sans-{w}.ttf", member="ARKai_C.ttf")
     for w in ("300", "400", "700")},  # ARKai_C.ttf = "Nowar Neo Sans CN Regular"
    download=f"{GH}{NW}Nowar-Neo-Sans/releases", rfn=True)

add("nowar-cnc", "有爱锐方", "Nowar C²", "hei", [], "Cyano Hao", 2019, "OFL-1.1", f"{GH}{NW}Nowar-CnC", f"{GH}{NW}Nowar-CnC",
    {w: e(REL(NW + "Nowar-CnC", "v0.2.1", f"NowarCnC-GB-{w}-0.2.1.7z"), f"nowar-cnc-{w}.ttf", member="bHEI00M.ttf")
     for w in ("300", "400", "700")},  # bHEI00M.ttf = "Nowar C² GB18030 Regular"
    download=f"{GH}{NW}Nowar-CnC/releases", rfn=True)

add("dinglie-huoban", "鼎猎伙伴体", "Dinglie Huoban", "hei", ["display"], "鼎猎咨询", 2024, "Author-Free", MKP(24554), MKP(24554),
    {"400": mk("鼎猎伙伴体_猫啃网.zip", "dingliehuobanfont20241217.ttf", "dinglie-huoban-400.ttf")})

add("dinglie-nuoyan", "鼎猎诺言体", "Dinglie Nuoyan", "hei", ["display"], "鼎猎咨询", 2025, "Author-Free", MKP(25421), MKP(25421),
    {"400": mk("鼎猎诺言体_猫啃网.zip", "dinglienuoyanfont20250330.ttf", "dinglie-nuoyan-400.ttf")})

# ---- rounded ------------------------------------------------------------------------
r = "GuiWonder/Shanggu"
add("shanggu-round", "尙古圆体", "Shanggu Round", "rounded", [], "GuiWonder", 2022, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "1.028", "ShangguRoundTTFs.7z"), f"ShangguRoundSC-{m}.ttf", member=f"ShangguRoundSC-{m}.ttf")
     for w, m in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r}/releases")

add("nowar-rounded", "有爱圆体", "Nowar Rounded", "rounded", [], "Cyano Hao", 2019, "OFL-1.1", f"{GH}{NW}Nowar-Rounded", f"{GH}{NW}Nowar-Rounded",
    {w: e(REL(NW + "Nowar-Rounded", "v0.3.0", f"NowarRounded-Bliz-{w}-0.3.0.7z"), f"nowar-rounded-{w}.ttf", member="2002.ttf")
     for w in ("300", "400", "700")},  # 2002.ttf = "Nowar Rounded CN UI" (normal width)
    download=f"{GH}{NW}Nowar-Rounded/releases", rfn=True)

# ---- kai ----------------------------------------------------------------------------
r = "GuiWonder/MoonStarsKai"
add("moonstars-kai", "月星楷", "MoonStarsKai", "kai", [], "GuiWonder", 2023, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {w: e(REL(r, "1.105", "MoonStarsKaiTTF.7z"), f"MoonStarsKai-{m}.ttf", member=f"MoonStarsKai-{m}.ttf")
     for w, m in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r}/releases")

r = "ickb2u/GoosequillKai"
add("goosequill-kai", "鹅管楷", "Goosequill Kai", "kai", [], "ickb2u", 2026, "Arphic-1999", ARPHIC, f"{GH}{r}",
    {w: e(REL(r, "v1.200", f"GoosequillKai-{m}.ttf"), f"GoosequillKai-{m}.ttf")
     for w, m in (("300", "Light"), ("400", "Regular"), ("700", "Bold"))},
    download=f"{GH}{r}/releases")

r = "wainshine/guangeti"
add("guange-kai", "馆阁楷", "GuanGe Kai", "kai", [], "wainshine", 2026, "OFL-1.1", f"{GH}{r}", f"{GH}{r}",
    {"400": e(REL(r, "v1.7.3", "GuanGeKai-v1.7.3.zip"), "GuanGeKai-Regular.ttf", member="GuanGeKai-Regular.ttf")},
    download=f"{GH}{r}/releases")  # inherits LXGW RFN, which our name doesn't use → rfn False

add("feng-kai", "风楷", "FengKai", "kai", [], "随星丷", 2021, "OFL-1.1", OFL, MKP(13664),
    {w: mk("风楷_猫啃网.zip", f"{m}.ttf", f"feng-kai-{w}.ttf") for w, m in (("300", "L"), ("400", "R"), ("700", "B"))})

# ---- handwriting --------------------------------------------------------------------
r = "Carlown/Clawd-Mono"
add("clawd-mono", "爪迹等宽", "Clawd Mono", "handwriting", ["kai"], "carlown", 2026, "Arphic-1999", ARPHIC, f"{GH}{r}",
    {w: e(REL(r, "v1.0", "ClawdMono-v1.0.zip"), f"clawd-mono-{w}.ttf", member="ClawdMono[wght].ttf", instance={"wght": int(w)})
     for w in ("300", "400", "700")},
    download=f"{GH}{r}/releases")

XIXI = [("xixi-xiguan", "吸管体", "Xiguan Ti", 62177, "吸管体-7838.otf", ["cute"]),
        ("xixi-bangbang", "棒棒体", "Bangbang Ti", 62169, "棒棒体-6638.otf", []),
        ("xixi-xiaoya", "小芽体", "Xiaoya Ti", 62161, "小芽体-4211.otf", []),
        ("xixi-renzhen", "认真体", "Renzhen Ti", 62154, "认真体-7771.otf", [])]
for id_, zh, en, mid, member, tags in XIXI:
    add(id_, zh, en, "handwriting", [], "xixi", 2026, "Arphic-1999", ARPHIC, MKP(mid),
        {"400": mk(f"{zh}_猫啃网.zip", member, f"{id_}-400.otf")}, tags=tags)

add("dinglie-xida", "鼎猎西大体", "Dinglie Xida", "handwriting", [], "鼎猎咨询", 2025, "Author-Free", MKP(25353), MKP(25353),
    {"400": mk("鼎猎西大体_猫啃网.zip", "dingliexidafont (20250329V2).ttf", "dinglie-xida-400.ttf")}, tags=["brush"])

add("dinglie-kejia", "鼎猎客家体", "Dinglie Hakka", "handwriting", ["display"], "鼎猎咨询", 2024, "Author-Free", MKP(22622), MKP(22622),
    {"400": mk("鼎猎客家体_猫啃网.zip", "鼎猎客家体.ttf", "dinglie-kejia-400.ttf")}, tags=["brush"])

add("starlove-sweety", "宅在家粉條甜", "StarLove Sweety", "handwriting", [], "天天宅在家", 2022, "Author-Free", MKP(14811), MKP(14811),
    {"400": tw("宅在家粉條甜1.0_猫啃网.zip", "宅在家粉條甜.ttf", "starlove-sweety-400.ttf")}, tags=["cute"])

add("starlove-marker", "宅在家麦克笔", "StarLove Marker", "handwriting", [], "天天宅在家", 2020, "Author-Free", MKP(10689), MKP(10689),
    {"400": tw("宅在家麦克笔1.0_猫啃网.zip", "宅在家麥克筆.ttf", "starlove-marker-400.ttf")})

add("starlove-pencil", "宅在家自动笔", "StarLove Pencil", "handwriting", [], "天天宅在家", 2019, "Author-Free", MKP(10631), MKP(10631),
    {"400": tw("宅在家自动笔2.0_猫啃网.zip", "宅在家自動筆20200605.ttf", "starlove-pencil-400.ttf")})

# ---- display ------------------------------------------------------------------------
add("xinyugong-zhuangjia-song", "新愚公装甲宋", "XinYuGong ZhuangJia Song", "display", ["song"], "新愚公", 2021, "OFL-1.1", OFL, MKP(10863),
    {"700": mk("新愚公装甲宋_猫啃网.zip", "新愚公装甲宋A.ttf", "xinyugong-zhuangjia-song-700.ttf")})  # single Heavy (900) style A

add("xinyugong-mimang", "新愚公迷茫体", "XinYuGong MiMang", "display", [], "新愚公", 2020, "OFL-1.1", OFL, MKP(7173),
    {"400": mk("新愚公迷茫体1.20_猫啃网.zip", "新愚公迷茫体.ttf", "xinyugong-mimang-400.ttf")})

add("dinglie-ciwei", "鼎猎刺猬体", "Dinglie Ciwei", "display", ["hei"], "鼎猎咨询", 2025, "Author-Free", MKP(24997), MKP(24997),
    {"400": mk("鼎猎刺猬体_猫啃网.zip", "dinglieciweifont20250217.ttf", "dinglie-ciwei-400.ttf")})

add("dinglie-songke", "鼎猎宋刻体", "Dinglie Songke", "song", [], "鼎猎咨询", 2024, "Author-Free", MKP(24569), MKP(24569),
    {"400": mk("鼎猎宋刻体_猫啃网.zip", "dingliesongtypeface20241217.ttf", "dinglie-songke-400.ttf")})

# no commit() — the main session runs all batches together
