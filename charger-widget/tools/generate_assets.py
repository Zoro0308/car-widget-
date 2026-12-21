import os
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "app" / "src" / "main" / "res"
DRAWABLE_DIR = RES_DIR / "drawable"
LAYOUT_DIR = RES_DIR / "layout"

DRAWABLE_DIR.mkdir(parents=True, exist_ok=True)
LAYOUT_DIR.mkdir(parents=True, exist_ok=True)

SPEEDS = {
    "slow": 1.55,    # Longer duration = slower chill cruise
    "normal": 1.00,  # Balanced highway cruise
    "fast": 0.62,    # Shorter duration = aggressive Fast & Furious speed
}

PHASES = {
    "morning": {
        "sun_cx": 252, "sun_cy": 38, "sun_r": 12,
        "halo_r": 44,
        "halo_inner": "#99FFD68A", "halo_mid": "#40FFA66B", "halo_outer": "#00FFA66B",
        "sun_core": "#FFF5D6",
        "cloud_main": "#D9FFF2E6", "cloud_shadow": "#88C9D6E8",
        "hill_far_top": "#7695B8", "hill_far_bot": "#4C6A8C",
        "hill_near_top": "#4A6D68", "hill_near_bot": "#2C4546",
        "city_fill": "#5A7596", "city_win": "#00FFFFFF",
        "palm_trunk": "#4B3B33", "palm_leaf": "#2F6B4F",
        "pole": "#5F6C7B", "lamp_head": "#D6DCE5", "lamp_glow_in": "#00FFE082", "lamp_glow_out": "#00FFE082",
        "asphalt": "#363B45", "asphalt_dark": "#232730", "curb": "#8E98A8",
        "stripe": "#F4C95D",
        "stars": False, "moon": False,
    },
    "noon": {
        "sun_cx": 168, "sun_cy": 22, "sun_r": 11,
        "halo_r": 38,
        "halo_inner": "#88FFFDF0", "halo_mid": "#30BEE6FF", "halo_outer": "#00BEE6FF",
        "sun_core": "#FFFFFF",
        "cloud_main": "#E8FFFFFF", "cloud_shadow": "#90B8CFE6",
        "hill_far_top": "#6D90B3", "hill_far_bot": "#486B8A",
        "hill_near_top": "#3E7A56", "hill_near_bot": "#244D38",
        "city_fill": "#68829E", "city_win": "#00FFFFFF",
        "palm_trunk": "#5C4738", "palm_leaf": "#297A4B",
        "pole": "#758291", "lamp_head": "#E2E8F0", "lamp_glow_in": "#00FFE082", "lamp_glow_out": "#00FFE082",
        "asphalt": "#3E4450", "asphalt_dark": "#282D36", "curb": "#A3AEBD",
        "stripe": "#FFD447",
        "stars": False, "moon": False,
    },
    "sunset": {
        "sun_cx": 258, "sun_cy": 68, "sun_r": 16,
        "halo_r": 58,
        "halo_inner": "#CCFF8A4C", "halo_mid": "#55D94F70", "halo_outer": "#006B2D5C",
        "sun_core": "#FFE08A",
        "cloud_main": "#CCFF9E7D", "cloud_shadow": "#997A436B",
        "hill_far_top": "#6A3E63", "hill_far_bot": "#382242",
        "hill_near_top": "#3A223A", "hill_near_bot": "#1D1324",
        "city_fill": "#2E1C36", "city_win": "#99FFD166",
        "palm_trunk": "#201324", "palm_leaf": "#1E1426",
        "pole": "#2B2233", "lamp_head": "#FFE27A", "lamp_glow_in": "#55FFCE5C", "lamp_glow_out": "#00FFCE5C",
        "asphalt": "#2B2633", "asphalt_dark": "#191520", "curb": "#6B5B73",
        "stripe": "#FFB74D",
        "stars": False, "moon": False,
    },
    "night": {
        "sun_cx": 262, "sun_cy": 30, "sun_r": 11,
        "halo_r": 36,
        "halo_inner": "#66C8E2FF", "halo_mid": "#266FA0D6", "halo_outer": "#001A2C4A",
        "sun_core": "#EAF4FF",
        "cloud_main": "#4D33496B", "cloud_shadow": "#381B2942",
        "hill_far_top": "#1E2B45", "hill_far_bot": "#111A2E",
        "hill_near_top": "#121C2E", "hill_near_bot": "#090E1A",
        "city_fill": "#101829", "city_win": "#CCFFE082",
        "palm_trunk": "#0B111E", "palm_leaf": "#0E1729",
        "pole": "#263145", "lamp_head": "#FFF0A6", "lamp_glow_in": "#88FFD966", "lamp_glow_out": "#00FFD966",
        "asphalt": "#1C2029", "asphalt_dark": "#0F1218", "curb": "#3D4759",
        "stripe": "#E6B84C",
        "stars": True, "moon": True,
    },
}

CAR_COLORS = {
    "black": {
        "top": "#4A515E", "mid": "#1D2129", "bot": "#0C0E12",
        "roof": "#2E3440", "highlight": "#8C96A8", "stripe": "#0A0C10",
    },
    "red": {
        "top": "#EF4444", "mid": "#B91C1C", "bot": "#5C0B0E",
        "roof": "#991B1B", "highlight": "#FCA5A5", "stripe": "#1A0505",
    },
    "silver": {
        "top": "#CBD5E1", "mid": "#7C8798", "bot": "#333B48",
        "roof": "#64748B", "highlight": "#F8FAFC", "stripe": "#1E242E",
    },
    "blue": {
        "top": "#3B82F6", "mid": "#1D4ED8", "bot": "#0E2259",
        "roof": "#1E3A8A", "highlight": "#93C5FD", "stripe": "#091538",
    },
    "orange": {
        "top": "#FB923C", "mid": "#EA580C", "bot": "#6E2305",
        "roof": "#C2410C", "highlight": "#FED7AA", "stripe": "#1F0D04",
    },
}


def write_xml(path: Path, content: str):
    path.write_text(content.strip() + "\n", encoding="utf-8")


def write_layer_layout(layout_name: str, drawable_name: str):
    xml = f"""<?xml version="1.0" encoding="utf-8"?>
<ProgressBar xmlns:android="http://schemas.android.com/apk/res/android"
    style="?android:attr/progressBarStyle"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@android:color/transparent"
    android:indeterminate="true"
    android:indeterminateOnly="true"
    android:indeterminateDrawable="@drawable/{drawable_name}" />
"""
    write_xml(LAYOUT_DIR / f"{layout_name}.xml", xml)


def generate_sky_layers():
    for phase, p in PHASES.items():
        cx, cy, r = p["sun_cx"], p["sun_cy"], p["sun_r"]
        hr = p["halo_r"]

        celestial_body = ""
        if p["moon"]:
            # Crescent moon
            celestial_body = f"""
            <path
                android:fillColor="{p['sun_core']}"
                android:pathData="M{cx},{cy - r} A{r},{r} 0 1,0 {cx},{cy + r} A{int(r*0.78)},{int(r*0.78)} 0 1,1 {cx},{cy - r} Z" />
            """
        else:
            celestial_body = f"""
            <path
                android:fillColor="{p['sun_core']}"
                android:pathData="M{cx - r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0" />
            """

        stars_group = ""
        stars_target = ""
        if p["stars"]:
            stars_group = """
            <group android:name="stars_a">
                <path android:fillColor="#E6FFFFFF" android:pathData="M28,18 l1.2,0 l0,1.2 l-1.2,0 z M74,12 l1.5,0 l0,1.5 l-1.5,0 z M126,24 l1.2,0 l0,1.2 l-1.2,0 z M190,14 l1.6,0 l0,1.6 l-1.6,0 z M226,28 l1.2,0 l0,1.2 l-1.2,0 z M300,18 l1.4,0 l0,1.4 l-1.4,0 z M50,36 l1.1,0 l0,1.1 l-1.1,0 z M158,34 l1.2,0 l0,1.2 l-1.2,0 z" />
            </group>
            <group android:name="stars_b">
                <path android:fillColor="#B3CDE4FF" android:pathData="M42,26 l1.3,0 l0,1.3 l-1.3,0 z M98,19 l1.2,0 l0,1.2 l-1.2,0 z M146,11 l1.5,0 l0,1.5 l-1.5,0 z M210,20 l1.3,0 l0,1.3 l-1.3,0 z M284,36 l1.2,0 l0,1.2 l-1.2,0 z M18,40 l1.1,0 l0,1.1 l-1.1,0 z" />
            </group>
            """
            stars_target = """
    <target android:name="stars_a">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="2400"
                android:propertyName="translateY"
                android:repeatCount="infinite"
                android:repeatMode="reverse"
                android:valueFrom="0"
                android:valueTo="0.8"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
    <target android:name="stars_b">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="3100"
                android:propertyName="translateY"
                android:repeatCount="infinite"
                android:repeatMode="reverse"
                android:valueFrom="0.8"
                android:valueTo="0"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
            """

        avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            {stars_group}
            <group android:name="celestial_pulse" android:pivotX="{cx}" android:pivotY="{cy}">
                <path android:pathData="M{cx - hr},{cy} a{hr},{hr} 0 1,0 {2*hr},0 a{hr},{hr} 0 1,0 {-2*hr},0">
                    <aapt:attr name="android:fillColor">
                        <gradient
                            android:type="radial"
                            android:centerX="{cx}"
                            android:centerY="{cy}"
                            android:gradientRadius="{hr}">
                            <item android:offset="0.0" android:color="{p['halo_inner']}" />
                            <item android:offset="0.48" android:color="{p['halo_mid']}" />
                            <item android:offset="1.0" android:color="{p['halo_outer']}" />
                        </gradient>
                    </aapt:attr>
                </path>
                {celestial_body}
            </group>
        </vector>
    </aapt:attr>

    <target android:name="celestial_pulse">
        <aapt:attr name="android:animation">
            <set android:ordering="together">
                <objectAnimator
                    android:duration="4200"
                    android:propertyName="scaleX"
                    android:repeatCount="infinite"
                    android:repeatMode="reverse"
                    android:valueFrom="0.96"
                    android:valueTo="1.05"
                    android:valueType="floatType" />
                <objectAnimator
                    android:duration="4200"
                    android:propertyName="scaleY"
                    android:repeatCount="infinite"
                    android:repeatMode="reverse"
                    android:valueFrom="0.96"
                    android:valueTo="1.05"
                    android:valueType="floatType" />
            </set>
        </aapt:attr>
    </target>
    {stars_target}
</animated-vector>
"""
        dname = f"avd_sky_{phase}"
        write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
        write_layer_layout(f"layer_sky_{phase}", dname)


def generate_clouds_layers():
    def cloud_tile(dx: int, main_c: str, sh_c: str) -> str:
        return f"""
        <path android:fillColor="{sh_c}"
            android:pathData="M{24+dx},38 C{24+dx},33 {30+dx},30 {36+dx},31 C{40+dx},24 {52+dx},23 {58+dx},29 C{65+dx},28 {72+dx},32 {72+dx},38 Z" />
        <path android:fillColor="{main_c}"
            android:pathData="M{26+dx},36 C{26+dx},32 {31+dx},29 {37+dx},30 C{41+dx},24 {52+dx},23 {57+dx},28 C{64+dx},27 {70+dx},31 {70+dx},36 Z" />

        <path android:fillColor="{sh_c}"
            android:pathData="M{138+dx},26 C{138+dx},21 {145+dx},18 {152+dx},19 C{157+dx},12 {172+dx},11 {179+dx},18 C{187+dx},17 {195+dx},21 {195+dx},26 Z" />
        <path android:fillColor="{main_c}"
            android:pathData="M{140+dx},24 C{140+dx},20 {146+dx},17 {152+dx},18 C{157+dx},12 {171+dx},11 {178+dx},17 C{185+dx},16 {193+dx},20 {193+dx},24 Z" />

        <path android:fillColor="{sh_c}"
            android:pathData="M{244+dx},44 C{244+dx},40 {250+dx},37 {256+dx},38 C{260+dx},33 {270+dx},33 {275+dx},37 C{281+dx},37 {286+dx},40 {286+dx},44 Z" />
        <path android:fillColor="{main_c}"
            android:pathData="M{246+dx},42 C{246+dx},39 {251+dx},36 {256+dx},37 C{260+dx},33 {269+dx},33 {274+dx},36 C{280+dx},36 {284+dx},39 {284+dx},42 Z" />
        """

    for phase, p in PHASES.items():
        tiles = cloud_tile(0, p["cloud_main"], p["cloud_shadow"]) + cloud_tile(320, p["cloud_main"], p["cloud_shadow"])
        for speed, mult in SPEEDS.items():
            dur = int(26000 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <group android:name="clouds_scroll">
                {tiles}
            </group>
        </vector>
    </aapt:attr>
    <target android:name="clouds_scroll">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateX"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="-320"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
</animated-vector>
"""
            dname = f"avd_clouds_{phase}_{speed}"
            write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
            write_layer_layout(f"layer_clouds_{phase}_{speed}", dname)


def generate_hills_layers():
    def hill_tile(dx: int, p: dict) -> str:
        # Smooth layered mountain ridges + subtle LA skyline buildings
        city_windows = ""
        if p["city_win"] != "#00FFFFFF":
            city_windows = f"""
            <path android:fillColor="{p['city_win']}"
                android:pathData="M{126+dx},88 h2 v2 h-2 z M{130+dx},88 h2 v2 h-2 z M{126+dx},93 h2 v2 h-2 z M{130+dx},97 h2 v2 h-2 z M{144+dx},80 h2 v2 h-2 z M{148+dx},80 h2 v2 h-2 z M{144+dx},85 h2 v2 h-2 z M{148+dx},90 h2 v2 h-2 z M{144+dx},95 h2 v2 h-2 z M{162+dx},86 h2 v2 h-2 z M{166+dx},91 h2 v2 h-2 z M{170+dx},86 h2 v2 h-2 z M{268+dx},88 h2 v2 h-2 z M{272+dx},93 h2 v2 h-2 z M{284+dx},84 h2 v2 h-2 z M{288+dx},89 h2 v2 h-2 z" />
            """
        return f"""
        <path android:pathData="M{0+dx},114 L{0+dx},90 C{28+dx},72 {56+dx},62 {84+dx},78 C{108+dx},90 {126+dx},82 {150+dx},74 C{178+dx},64 {204+dx},72 {230+dx},86 C{256+dx},70 {286+dx},66 {320+dx},90 L{320+dx},114 Z">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="0" android:startY="64" android:endX="0" android:endY="114">
                    <item android:offset="0.0" android:color="{p['hill_far_top']}" />
                    <item android:offset="1.0" android:color="{p['hill_far_bot']}" />
                </gradient>
            </aapt:attr>
        </path>

        <path android:fillColor="{p['city_fill']}"
            android:pathData="M{122+dx},114 v-30 h14 v30 z M{140+dx},114 v-38 h14 v38 z M{158+dx},114 v-32 h16 v32 z M{176+dx},114 v-22 h12 v22 z M{264+dx},114 v-28 h14 v28 z M{280+dx},114 v-34 h14 v34 z" />
        {city_windows}

        <path android:pathData="M{0+dx},114 L{0+dx},98 C{36+dx},88 {74+dx},94 {108+dx},102 C{144+dx},92 {186+dx},90 {224+dx},101 C{256+dx},92 {290+dx},90 {320+dx},98 L{320+dx},114 Z">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="0" android:startY="88" android:endX="0" android:endY="114">
                    <item android:offset="0.0" android:color="{p['hill_near_top']}" />
                    <item android:offset="1.0" android:color="{p['hill_near_bot']}" />
                </gradient>
            </aapt:attr>
        </path>
        """

    for phase, p in PHASES.items():
        tiles = hill_tile(0, p) + hill_tile(320, p)
        for speed, mult in SPEEDS.items():
            dur = int(11500 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <group android:name="hills_scroll">
                {tiles}
            </group>
        </vector>
    </aapt:attr>
    <target android:name="hills_scroll">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateX"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="-320"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
</animated-vector>
"""
            dname = f"avd_hills_{phase}_{speed}"
            write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
            write_layer_layout(f"layer_hills_{phase}_{speed}", dname)


def generate_roadside_layers():
    def palm(x: int, y_base: int, h: int, p: dict) -> str:
        tx = x + 3
        ty = y_base - h
        return f"""
        <path android:fillColor="{p['palm_trunk']}"
            android:pathData="M{x},{y_base} Q{x+4},{y_base - h//2} {tx},{ty} L{tx+2.5},{ty} Q{x+7},{y_base - h//2} {x+3.5},{y_base} Z" />
        <path android:fillColor="{p['palm_leaf']}"
            android:pathData="M{tx+1},{ty} Q{tx-10},{ty-5} {tx-16},{ty+3} Q{tx-8},{ty-1} {tx+1},{ty+1} Z
                              M{tx+1},{ty} Q{tx-7},{ty-11} {tx-13},{ty-6} Q{tx-5},{ty-6} {tx+1},{ty+1} Z
                              M{tx+1},{ty} Q{tx+2},{ty-12} {tx+9},{ty-9} Q{tx+4},{ty-6} {tx+1},{ty+1} Z
                              M{tx+1},{ty} Q{tx+12},{ty-6} {tx+18},{ty+2} Q{tx+10},{ty-1} {tx+1},{ty+1} Z
                              M{tx+1},{ty+1} Q{tx+9},{ty+3} {tx+14},{ty+9} Q{tx+7},{ty+4} {tx+1},{ty+2} Z" />
        """

    def lamp(x: int, p: dict) -> str:
        glow = ""
        if p["lamp_glow_in"] != "#00FFE082":
            glow = f"""
            <path android:pathData="M{x+6},65 L{x+16},65 L{x+32},116 L{x-10},116 Z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="{x+11}" android:startY="65" android:endX="{x+11}" android:endY="116">
                        <item android:offset="0.0" android:color="{p['lamp_glow_in']}" />
                        <item android:offset="1.0" android:color="{p['lamp_glow_out']}" />
                    </gradient>
                </aapt:attr>
            </path>
            """
        return f"""
        {glow}
        <path android:fillColor="{p['pole']}"
            android:pathData="M{x},62 h2.4 v52 h-2.4 z M{x},62 h13 v2.4 h-13 z" />
        <path android:fillColor="{p['lamp_head']}"
            android:pathData="M{x+8},64.4 h6 v2.4 h-6 z" />
        """

    def roadside_tile(dx: int, p: dict) -> str:
        return (
            palm(28 + dx, 114, 42, p)
            + lamp(84 + dx, p)
            + palm(156 + dx, 114, 36, p)
            + palm(182 + dx, 114, 46, p)
            + lamp(244 + dx, p)
            + palm(296 + dx, 114, 38, p)
        )

    for phase, p in PHASES.items():
        tiles = roadside_tile(0, p) + roadside_tile(320, p)
        for speed, mult in SPEEDS.items():
            dur = int(4200 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <group android:name="roadside_scroll">
                {tiles}
            </group>
        </vector>
    </aapt:attr>
    <target android:name="roadside_scroll">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateX"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="-320"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
</animated-vector>
"""
            dname = f"avd_roadside_{phase}_{speed}"
            write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
            write_layer_layout(f"layer_roadside_{phase}_{speed}", dname)


def generate_road_layers():
    def road_stripes(dx: int, stripe_color: str, curb_color: str) -> str:
        dashes = " ".join(
            f"M{10 + i*64 + dx},127 h34 v3 h-34 z" for i in range(5)
        )
        curbs = " ".join(
            f"M{i*32 + dx},114 h18 v2 h-18 z" for i in range(10)
        )
        return f"""
        <path android:fillColor="{curb_color}" android:pathData="{curbs}" />
        <path android:fillColor="{stripe_color}" android:pathData="{dashes}" />
        """

    for phase, p in PHASES.items():
        asphalt = p["asphalt"]
        asphalt_dark = p["asphalt_dark"]
        asphalt_zero = "#00" + asphalt[1:]
        dark_zero = "#00" + asphalt_dark[1:]
        stripes = road_stripes(0, p["stripe"], p["curb"]) + road_stripes(320, p["stripe"], p["curb"])

        for speed, mult in SPEEDS.items():
            dur = int(1250 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">

            <!-- Asphalt highway with soft feathered left & right transparent edges -->
            <path android:pathData="M0,114 h320 v26 h-320 z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="0" android:startY="126" android:endX="320" android:endY="126">
                        <item android:offset="0.0" android:color="{asphalt_zero}" />
                        <item android:offset="0.07" android:color="{asphalt}" />
                        <item android:offset="0.93" android:color="{asphalt}" />
                        <item android:offset="1.0" android:color="{asphalt_zero}" />
                    </gradient>
                </aapt:attr>
            </path>
            <path android:pathData="M0,140 h320 v3 h-320 z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="0" android:startY="141" android:endX="320" android:endY="141">
                        <item android:offset="0.0" android:color="{dark_zero}" />
                        <item android:offset="0.07" android:color="{asphalt_dark}" />
                        <item android:offset="0.93" android:color="{asphalt_dark}" />
                        <item android:offset="1.0" android:color="{dark_zero}" />
                    </gradient>
                </aapt:attr>
            </path>

            <group android:name="road_scroll">
                {stripes}
            </group>
        </vector>
    </aapt:attr>
    <target android:name="road_scroll">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateX"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="-320"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
</animated-vector>
"""
            dname = f"avd_road_{phase}_{speed}"
            write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
            write_layer_layout(f"layer_road_{phase}_{speed}", dname)


def generate_lights_layers():
    # Headlight beam + taillight glow per time phase (strongest at night & sunset)
    light_specs = {
        "morning": ("#22FFF3C4", "#00FFF3C4", "#22FF3B30", "#00FF3B30"),
        "noon": ("#14FFFFFF", "#00FFFFFF", "#18FF3B30", "#00FF3B30"),
        "sunset": ("#66FFE082", "#00FFE082", "#55FF3B30", "#00FF3B30"),
        "night": ("#B8FFF2B2", "#00FFF2B2", "#88FF2A2A", "#00FF2A2A"),
    }
    for phase, (hl_in, hl_out, tl_in, tl_out) in light_specs.items():
        avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <group android:name="beam_vibe">
                <!-- Twin headlight cone projecting forward onto asphalt -->
                <path android:pathData="M214,108 L316,96 L316,138 L214,116 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="214" android:startY="114" android:endX="316" android:endY="114">
                            <item android:offset="0.0" android:color="{hl_in}" />
                            <item android:offset="1.0" android:color="{hl_out}" />
                        </gradient>
                    </aapt:attr>
                </path>
                <!-- Rear red Charger taillight halo -->
                <path android:pathData="M80,108 L44,104 L44,122 L80,115 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="80" android:startY="112" android:endX="44" android:endY="112">
                            <item android:offset="0.0" android:color="{tl_in}" />
                            <item android:offset="1.0" android:color="{tl_out}" />
                        </gradient>
                    </aapt:attr>
                </path>
            </group>
        </vector>
    </aapt:attr>
    <target android:name="beam_vibe">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="160"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateY"
                android:repeatCount="infinite"
                android:repeatMode="reverse"
                android:valueFrom="0"
                android:valueTo="-0.7"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
</animated-vector>
"""
        dname = f"avd_lights_{phase}"
        write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
        write_layer_layout(f"layer_lights_{phase}", dname)


def generate_charger_layers():
    def wheel_group(name: str, cx: int, cy: int) -> str:
        return f"""
        <group android:name="{name}" android:pivotX="{cx}" android:pivotY="{cy}">
            <!-- Thick muscle tire -->
            <path android:fillColor="#111318"
                android:pathData="M{cx-13},{cy} a13,13 0 1,0 26,0 a13,13 0 1,0 -26,0" />
            <!-- Subtle tire sidewall ring -->
            <path android:fillColor="#232730"
                android:pathData="M{cx-10.5},{cy} a10.5,10.5 0 1,0 21,0 a10.5,10.5 0 1,0 -21,0" />
            <!-- Deep-dish chrome rim outer lip -->
            <path android:fillColor="#CBD5E1"
                android:pathData="M{cx-8.5},{cy} a8.5,8.5 0 1,0 17,0 a8.5,8.5 0 1,0 -17,0" />
            <!-- Dark brake rotor cavity -->
            <path android:fillColor="#1E242E"
                android:pathData="M{cx-6.8},{cy} a6.8,6.8 0 1,0 13.6,0 a6.8,6.8 0 1,0 -13.6,0" />
            <!-- 5 classic American Racing Torq-Thrust spokes -->
            <path android:fillColor="#E2E8F0"
                android:pathData="M{cx-1.3},{cy-7} h2.6 v14 h-2.6 z M{cx-7},{cy-1.3} h14 v2.6 h-14 z M{cx-5.2},{cy-4.6} l9.4,9.4 l-1.6,1.6 l-9.4,-9.4 z" />
            <!-- Center chrome spinner cap -->
            <path android:fillColor="#F8FAFC"
                android:pathData="M{cx-2.4},{cy} a2.4,2.4 0 1,0 4.8,0 a2.4,2.4 0 1,0 -4.8,0" />
        </group>
        """

    for color_key, c in CAR_COLORS.items():
        for speed, mult in SPEEDS.items():
            wheel_dur = int(420 * mult)
            bounce_dur = int(150 * mult)
            puff_dur = int(680 * mult)

            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">

            <!-- Soft ground contact shadow beneath Charger -->
            <path android:pathData="M72,129 C72,126 105,125 148,125 C192,125 224,126 224,129 C224,132 192,134 148,134 C105,134 72,132 72,129 Z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="72" android:startY="129" android:endX="224" android:endY="129">
                        <item android:offset="0.0" android:color="#00000000" />
                        <item android:offset="0.14" android:color="#99000000" />
                        <item android:offset="0.86" android:color="#99000000" />
                        <item android:offset="1.0" android:color="#00000000" />
                    </gradient>
                </aapt:attr>
            </path>

            <!-- Drifting V8 exhaust vapor puffs -->
            <group android:name="exhaust_1">
                <path android:fillColor="#66CBD5E1"
                    android:pathData="M71,120 a3.5,3.5 0 1,0 7,0 a3.5,3.5 0 1,0 -7,0" />
            </group>
            <group android:name="exhaust_2">
                <path android:fillColor="#4494A3B8"
                    android:pathData="M70,119 a4.5,4.5 0 1,0 9,0 a4.5,4.5 0 1,0 -9,0" />
            </group>

            <!-- Dom's 1970 Dodge Charger R/T body with V8 idle rumble -->
            <group android:name="charger_body">
                <!-- Iconic exposed chrome V8 Supercharger / Blower sticking through hood -->
                <!-- Lower ribbed intake manifold -->
                <path android:fillColor="#64748B"
                    android:pathData="M174,97 h22 v5 h-22 z" />
                <!-- Main metallic chrome blower housing -->
                <path android:pathData="M175,92 h22 v6 h-22 z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="175" android:startY="92" android:endX="175" android:endY="98">
                            <item android:offset="0.0" android:color="#F8FAFC" />
                            <item android:offset="0.5" android:color="#94A3B8" />
                            <item android:offset="1.0" android:color="#475569" />
                        </gradient>
                    </aapt:attr>
                </path>
                <!-- Bug-catcher chrome scoop -->
                <path android:pathData="M177,86 L201,87 L202,93 L176,93 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="177" android:startY="86" android:endX="177" android:endY="93">
                            <item android:offset="0.0" android:color="#FFFFFF" />
                            <item android:offset="0.45" android:color="#CBD5E1" />
                            <item android:offset="1.0" android:color="#64748B" />
                        </gradient>
                    </aapt:attr>
                </path>
                <!-- Iconic red butterfly intake valves inside front of blower scoop -->
                <path android:fillColor="#1A1D24"
                    android:pathData="M198,87.5 h4.2 v5 h-4.2 z" />
                <path android:fillColor="#EF4444"
                    android:pathData="M199.5,88.3 h2.2 v3.4 h-2.2 z" />
                <!-- Front drive pulley & belt -->
                <path android:fillColor="#334155"
                    android:pathData="M196,94 h3 v7 h-3 z" />

                <!-- Fastback roof & flying buttress C-pillar -->
                <path android:fillColor="{c['roof']}"
                    android:pathData="M96,102 L114,89 C124,87 142,87 154,89 L167,101 Z" />

                <!-- Tinted side windows with sleek diagonal glass reflection -->
                <path android:fillColor="#162233"
                    android:pathData="M111,100 L121,91 L153,91 L162,100 Z" />
                <path android:fillColor="#38BDF8" android:fillAlpha="0.25"
                    android:pathData="M124,91 L133,91 L125,100 L116,100 Z M143,91 L148,91 L140,100 L135,100 Z" />
                <!-- Chrome window trim & B-pillar divider -->
                <path android:fillColor="#94A3B8"
                    android:pathData="M137,91 h1.8 v9 h-1.8 z" />

                <!-- Main sculpted 1970 Charger muscle body (coke-bottle profile + long flat hood) -->
                <path android:pathData="M79,104 L98,101 L166,100 L213,102 L217,106 L216,118 L207,120 L82,120 L78,116 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="148" android:startY="100" android:endX="148" android:endY="120">
                            <item android:offset="0.0" android:color="{c['top']}" />
                            <item android:offset="0.48" android:color="{c['mid']}" />
                            <item android:offset="1.0" android:color="{c['bot']}" />
                        </gradient>
                    </aapt:attr>
                </path>

                <!-- Sleek metallic top body reflection crease -->
                <path android:fillColor="{c['highlight']}" android:fillAlpha="0.45"
                    android:pathData="M82,104 L166,101.5 L212,103.5 L212,105 L166,103.2 L82,105.5 Z" />

                <!-- Iconic Charger side door scallop & shadow seam -->
                <path android:fillColor="{c['stripe']}" android:fillAlpha="0.55"
                    android:pathData="M126,102 h1.2 v17 h-1.2 z M164,102 h1.2 v17 h-1.2 z M132,109 L158,108 L158,112 L132,111 Z" />

                <!-- Chrome door handle & side mirror -->
                <path android:fillColor="#E2E8F0"
                    android:pathData="M132,105 h5 v1.6 h-5 z" />
                <path android:fillColor="#94A3B8"
                    android:pathData="M161,97 h5 v2.8 h-5 z" />

                <!-- Aggressive recessed black front grille & quad headlight housing -->
                <path android:fillColor="#0B0D12"
                    android:pathData="M212,104 h5 v11 h-5 z" />
                <path android:fillColor="#FFF3B0"
                    android:pathData="M214,106 h3 v4 h-3 z" />

                <!-- Full-width red Charger rear taillight -->
                <path android:fillColor="#EF4444"
                    android:pathData="M78,106 h3.5 v5.5 h-3.5 z" />
                <!-- Side marker lights -->
                <path android:fillColor="#F59E0B"
                    android:pathData="M206,112 h4 v1.6 h-4 z" />
                <path android:fillColor="#EF4444"
                    android:pathData="M83,112 h4 v1.6 h-4 z" />

                <!-- Heavy chrome front & rear bumpers + chrome exhaust tip -->
                <path android:fillColor="#E2E8F0"
                    android:pathData="M75,114 h6 v4.5 h-6 z M213,113 h6 v4.5 h-6 z" />
                <path android:fillColor="#94A3B8"
                    android:pathData="M74,119 h8 v2.2 h-8 z" />

                <!-- Deep wheel well cutouts -->
                <path android:fillColor="#090B0F"
                    android:pathData="M91,119 a15,15 0 0,1 30,0 z M177,119 a15,15 0 0,1 30,0 z" />
            </group>

            <!-- Spinning deep-dish muscle wheels -->
            {wheel_group("wheel_rear", 106, 119)}
            {wheel_group("wheel_front", 192, 119)}

        </vector>
    </aapt:attr>

    <target android:name="charger_body">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{bounce_dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateY"
                android:repeatCount="infinite"
                android:repeatMode="reverse"
                android:valueFrom="0"
                android:valueTo="-0.8"
                android:valueType="floatType" />
        </aapt:attr>
    </target>

    <target android:name="wheel_rear">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{wheel_dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="rotation"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="360"
                android:valueType="floatType" />
        </aapt:attr>
    </target>

    <target android:name="wheel_front">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="{wheel_dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="rotation"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="360"
                android:valueType="floatType" />
        </aapt:attr>
    </target>

    <target android:name="exhaust_1">
        <aapt:attr name="android:animation">
            <set android:ordering="together">
                <objectAnimator
                    android:duration="{puff_dur}"
                    android:interpolator="@android:interpolator/linear"
                    android:propertyName="translateX"
                    android:repeatCount="infinite"
                    android:repeatMode="restart"
                    android:valueFrom="0"
                    android:valueTo="-28"
                    android:valueType="floatType" />
                <objectAnimator
                    android:duration="{puff_dur}"
                    android:interpolator="@android:interpolator/linear"
                    android:propertyName="translateY"
                    android:repeatCount="infinite"
                    android:repeatMode="restart"
                    android:valueFrom="0"
                    android:valueTo="-7"
                    android:valueType="floatType" />
            </set>
        </aapt:attr>
    </target>

    <target android:name="exhaust_2">
        <aapt:attr name="android:animation">
            <set android:ordering="together">
                <objectAnimator
                    android:duration="{puff_dur}"
                    android:startOffset="{puff_dur // 2}"
                    android:interpolator="@android:interpolator/linear"
                    android:propertyName="translateX"
                    android:repeatCount="infinite"
                    android:repeatMode="restart"
                    android:valueFrom="0"
                    android:valueTo="-34"
                    android:valueType="floatType" />
                <objectAnimator
                    android:duration="{puff_dur}"
                    android:startOffset="{puff_dur // 2}"
                    android:interpolator="@android:interpolator/linear"
                    android:propertyName="translateY"
                    android:repeatCount="infinite"
                    android:repeatMode="restart"
                    android:valueFrom="0"
                    android:valueTo="-10"
                    android:valueType="floatType" />
            </set>
        </aapt:attr>
    </target>
</animated-vector>
"""
            dname = f"avd_car_{color_key}_{speed}"
            write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
            write_layer_layout(f"layer_car_{color_key}_{speed}", dname)


def generate_rain_layers():
    streaks = []
    coords = [
        (20, 10), (58, 42), (96, 18), (134, 60), (172, 24),
        (210, 52), (248, 12), (286, 48), (38, 92), (82, 110),
        (124, 88), (166, 118), (208, 94), (252, 112), (298, 86),
    ]
    for dy in (0, -150):
        for x, y in coords:
            streaks.append(f"M{x},{y+dy} l-5,14 l1.2,0.5 l5,-14 z")
    rain_path = " ".join(streaks)

    for speed, mult in SPEEDS.items():
        dur = int(700 * mult)
        avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <group android:name="rain_fall">
                <path android:fillColor="#66BFE0FF" android:pathData="{rain_path}" />
            </group>
        </vector>
    </aapt:attr>
    <target android:name="rain_fall">
        <aapt:attr name="android:animation">
            <set android:ordering="together">
                <objectAnimator
                    android:duration="{dur}"
                    android:interpolator="@android:interpolator/linear"
                    android:propertyName="translateY"
                    android:repeatCount="infinite"
                    android:repeatMode="restart"
                    android:valueFrom="0"
                    android:valueTo="150"
                    android:valueType="floatType" />
                <objectAnimator
                    android:duration="{dur}"
                    android:interpolator="@android:interpolator/linear"
                    android:propertyName="translateX"
                    android:repeatCount="infinite"
                    android:repeatMode="restart"
                    android:valueFrom="0"
                    android:valueTo="-48"
                    android:valueType="floatType" />
            </set>
        </aapt:attr>
    </target>
</animated-vector>
"""
        dname = f"avd_weather_rain_{speed}"
        write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
        write_layer_layout(f"layer_weather_rain_{speed}", dname)


def generate_launcher_icon():
    icon = """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:fillColor="#0D1320" android:pathData="M0,0 h108 v108 h-108 z" />
    <path android:fillColor="#1F2430" android:pathData="M0,72 h108 v18 h-108 z" />
    <path android:fillColor="#F4C95D" android:pathData="M8,80 h20 v2.5 h-20 z M44,80 h20 v2.5 h-20 z M80,80 h20 v2.5 h-20 z" />
    <!-- Mini 1970 Charger silhouette with chrome blower -->
    <path android:fillColor="#CBD5E1" android:pathData="M62,47 h13 v5 h-13 z" />
    <path android:fillColor="#EF4444" android:pathData="M73,48 h2.5 v3 h-2.5 z" />
    <path android:fillColor="#2E3440" android:pathData="M28,55 L38,47 L56,47 L63,55 Z" />
    <path android:fillColor="#1C2026" android:pathData="M18,56 L86,55 L89,60 L88,68 L18,68 Z" />
    <path android:fillColor="#FFF3B0" android:pathData="M86,58 h3 v3.5 h-3 z" />
    <path android:fillColor="#EF4444" android:pathData="M18,58 h3 v4 h-3 z" />
    <path android:fillColor="#111318" android:pathData="M28,68 a7.5,7.5 0 1,0 15,0 a7.5,7.5 0 1,0 -15,0 M65,68 a7.5,7.5 0 1,0 15,0 a7.5,7.5 0 1,0 -15,0" />
    <path android:fillColor="#CBD5E1" android:pathData="M31.5,68 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0 M68.5,68 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0" />
</vector>
"""
    write_xml(DRAWABLE_DIR / "ic_launcher_charger.xml", icon)


def validate_all_xml():
    xml_files = list(RES_DIR.rglob("*.xml"))
    for f in xml_files:
        ET.parse(f)
    print(f"Generated and validated {len(xml_files)} XML resource files successfully.")


if __name__ == "__main__":
    generate_sky_layers()
    generate_clouds_layers()
    generate_hills_layers()
    generate_roadside_layers()
    generate_road_layers()
    generate_lights_layers()
    generate_charger_layers()
    generate_rain_layers()
    generate_launcher_icon()
    validate_all_xml()
