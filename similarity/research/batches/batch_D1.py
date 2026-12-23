# 23 Dec 2026: fonts visitors searched for (batch D, part 1: the two on GitHub)
import sys; sys.path.insert(0, "similarity/scripts")
from add_fonts import add, e, commit
GH = "https://github.com/"

add("swei-marker-leg", "狮尾麦腿黑体", "Swei Marker Leg", "hei", ["display"], "max32002（姚俊宇）", 2020, "OFL-1.1",
    GH + "max32002/swei-marker-leg/blob/master/SIL_Open_Font_License_1.1.txt", GH + "max32002/swei-marker-leg",
    {"400": e("https://raw.githubusercontent.com/max32002/swei-marker-leg/master/CJK%20SC/SweiMarkerLegCJKsc-Regular.ttf",
              "SweiMarkerLegCJKsc-Regular.ttf")})

WX = GH + "GJH15344405335/gongxifacai-wuxia-font"
add("gongxifacai-wuxia", "龚禧发财武侠体", "GongXiFaCai Wuxia", "handwriting", ["display"], "龚禧发财", 2026, "OFL-1.1",
    WX + "/blob/HEAD/OFL.txt", WX,
    {"400": e(WX + "/releases/download/v1.0.0/GongXiFaCaiWuxia-Regular.ttf", "GongXiFaCaiWuxia-Regular.ttf")},
    download=WX + "/releases", tags=["brush"])
commit()
