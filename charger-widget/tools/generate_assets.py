import math
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "app" / "src" / "main" / "res"
DRAWABLE_DIR = RES_DIR / "drawable"
LAYOUT_DIR = RES_DIR / "layout"

DRAWABLE_DIR.mkdir(parents=True, exist_ok=True)
LAYOUT_DIR.mkdir(parents=True, exist_ok=True)

SPEEDS = {
    "slow": 1.55,    # Chill cruise
    "normal": 1.00,  # Balanced highway cruise
    "fast": 0.62,    # Highway run
}

PHASES = {
    "morning": {
        "sun_cx": 248, "sun_cy": 40, "sun_r": 9.5,
        "halo_r": 60,
        "halo_s0": "#B8FFF0C4", "halo_s1": "#58FFBA82", "halo_s2": "#1EFFA078", "halo_s3": "#00FFA078",
        "sun_core": "#FFF9E6",
        "haze_in": "#3CFFE0B8", "haze_mid": "#1CFFC499", "haze_out": "#00FFB88A",
        "cloud_top": "#DCFFF6EB", "cloud_mid": "#B4EAD9CC", "cloud_base": "#668CA0B8", "cloud_zero": "#00788CA8",
        "cloud_rim_top": "#78FFFDF8", "cloud_rim_bot": "#00FFFDF8", "cirrus": "#30FFF5E8",
        "hill_far_top": "#7693B0", "hill_far_bot": "#4B6888",
        "hill_near_top": "#3C5A5B", "hill_near_bot": "#23383C",
        "city_far_top": "#68829E", "city_far_bot": "#8DA3BA",
        "city_top": "#4B6682", "city_bot": "#7D95AE", "city_win": "#00FFFFFF",
        "palm_trunk": "#3B312B", "palm_leaf": "#28483E",
        "pole": "#4C5866", "lamp_head": "#39434F", "lamp_on": False,
        "lamp_core": "#00FFE082", "lamp_mid": "#00FFE082", "lamp_soft": "#00FFE082", "lamp_out": "#00FFE082",
        "lamp_pool_in": "#00FFE082", "lamp_pool_mid": "#00FFE082",
        "asphalt_bands": ["#393F4A", "#333943", "#2D323C", "#262A33", "#1E222A"],
        "shoulder": "#262B34", "fog_line": "#99D8E0EB", "guardrail": "#6C7888", "guard_post": "#4A5462",
        "stripe": "#E6BE5A", "sheen": "#14FFE6B3",
        "stars": False, "moon": False,
    },
    "noon": {
        "sun_cx": 176, "sun_cy": 14, "sun_r": 7.5,
        "halo_r": 68,
        "halo_s0": "#78FFFFFF", "halo_s1": "#32DEF2FF", "halo_s2": "#12C4E8FF", "halo_s3": "#00C4E8FF",
        "sun_core": "#F5FBFF",
        "haze_in": "#2CE4F3FF", "haze_mid": "#14CBE6FF", "haze_out": "#00D0ECFF",
        "cloud_top": "#E8FFFFFF", "cloud_mid": "#C4E6F2FC", "cloud_base": "#667CA4CC", "cloud_zero": "#006E9AC4",
        "cloud_rim_top": "#82FFFFFF", "cloud_rim_bot": "#00FFFFFF", "cirrus": "#2EFFFFFF",
        "hill_far_top": "#7094B5", "hill_far_bot": "#4B6E90",
        "hill_near_top": "#3A6450", "hill_near_bot": "#224234",
        "city_far_top": "#7390AD", "city_far_bot": "#99B5CF",
        "city_top": "#55728F", "city_bot": "#8AA8C4", "city_win": "#00FFFFFF",
        "palm_trunk": "#473A30", "palm_leaf": "#26523C",
        "pole": "#5A6674", "lamp_head": "#46505C", "lamp_on": False,
        "lamp_core": "#00FFE082", "lamp_mid": "#00FFE082", "lamp_soft": "#00FFE082", "lamp_out": "#00FFE082",
        "lamp_pool_in": "#00FFE082", "lamp_pool_mid": "#00FFE082",
        "asphalt_bands": ["#434A57", "#3C434F", "#343A45", "#2C313B", "#232831"],
        "shoulder": "#2C323D", "fog_line": "#A8E2E8F0", "guardrail": "#7D8999", "guard_post": "#566170",
        "stripe": "#ECC44D", "sheen": "#12FFFFFF",
        "stars": False, "moon": False,
    },
    "sunset": {
        "sun_cx": 254, "sun_cy": 68, "sun_r": 14.5,
        "halo_r": 76,
        "halo_s0": "#E4FFF0B8", "halo_s1": "#86FF9454", "halo_s2": "#30D94F70", "halo_s3": "#006B2D5C",
        "sun_core": "#FFF0B8",
        "haze_in": "#4CFFB36E", "haze_mid": "#26FF7B59", "haze_out": "#00FF8552",
        "cloud_top": "#B8FFA87A", "cloud_mid": "#88C26878", "cloud_base": "#44522C54", "cloud_zero": "#004A2850",
        "cloud_rim_top": "#66FFD29E", "cloud_rim_bot": "#00FFD29E", "cirrus": "#34FFC08A",
        "hill_far_top": "#663D5E", "hill_far_bot": "#341F3D",
        "hill_near_top": "#311D34", "hill_near_bot": "#181020",
        "city_far_top": "#4A2A48", "city_far_bot": "#693F58",
        "city_top": "#26152F", "city_bot": "#4D2C49", "city_win": "#B8FFD878",
        "palm_trunk": "#1A1020", "palm_leaf": "#181022",
        "pole": "#241B2D", "lamp_head": "#FFE58A", "lamp_on": True,
        "lamp_core": "#4EFFE28A", "lamp_mid": "#20FFC660", "lamp_soft": "#0AFFB84D", "lamp_out": "#00FFB84D",
        "lamp_pool_in": "#2EFFC966", "lamp_pool_mid": "#12FFB84D",
        "asphalt_bands": ["#2D2736", "#27212F", "#211C28", "#1B1621", "#14101A"],
        "shoulder": "#1C1724", "fog_line": "#70B8A0B8", "guardrail": "#4A3C54", "guard_post": "#2F2438",
        "stripe": "#E0A24A", "sheen": "#1EFF9E66",
        "stars": False, "moon": False,
    },
    "night": {
        "sun_cx": 256, "sun_cy": 29, "sun_r": 10.2,
        "halo_r": 50,
        "halo_s0": "#38B8D8FF", "halo_s1": "#186298CC", "halo_s2": "#08284D85", "halo_s3": "#00102040",
        "sun_core": "#F0F7FF",
        "haze_in": "#242B426B", "haze_mid": "#101E3459", "haze_out": "#001C2E4F",
        "cloud_top": "#4448628A", "cloud_mid": "#2C263856", "cloud_base": "#1418263E", "cloud_zero": "#00121C30",
        "cloud_rim_top": "#248CB2DE", "cloud_rim_bot": "#008CB2DE", "cirrus": "#1C6888B8",
        "hill_far_top": "#1A2740", "hill_far_bot": "#0E1629",
        "hill_near_top": "#0F1829", "hill_near_bot": "#070B14",
        "city_far_top": "#142036", "city_far_bot": "#1D2C47",
        "city_top": "#0B1220", "city_bot": "#17233B", "city_win": "#D4FFE28A",
        "palm_trunk": "#080D18", "palm_leaf": "#0A1120",
        "pole": "#1D2638", "lamp_head": "#FFF2B2", "lamp_on": True,
        "lamp_core": "#5CFFEA94", "lamp_mid": "#26FFD26E", "lamp_soft": "#0BFFC452", "lamp_out": "#00FFC452",
        "lamp_pool_in": "#36FFD466", "lamp_pool_mid": "#15FFC452",
        "asphalt_bands": ["#1E232F", "#1A1E28", "#151921", "#10141B", "#0C0F15"],
        "shoulder": "#12161E", "fog_line": "#5C8FA3BF", "guardrail": "#303B4F", "guard_post": "#1F2736",
        "stripe": "#C9A347", "sheen": "#18A3C4FF",
        "stars": True, "moon": True,
    },
}

CAR_COLORS = {
    "black": {
        "sky_top": "#434C5C", "mid": "#10131A", "crease_dark": "#050609", "bot": "#080A0F",
        "rocker_bounce": "#222936", "roof": "#1E2430", "highlight": "#A8B8CC",
        "stripe": "#030406", "scoop": "#161A22", "rim": "#B8C8DC",
    },
    "red": {
        "sky_top": "#9E2A3E", "mid": "#4D0B16", "crease_dark": "#1E0308", "bot": "#28050B",
        "rocker_bounce": "#4E121D", "roof": "#611321", "highlight": "#E68394",
        "stripe": "#160206", "scoop": "#3B0811", "rim": "#ECA6B3",
    },
    "green": {
        "sky_top": "#287565", "mid": "#0C382F", "crease_dark": "#041713", "bot": "#06211B",
        "rocker_bounce": "#16443A", "roof": "#12483D", "highlight": "#76C4B3",
        "stripe": "#03120F", "scoop": "#092A23", "rim": "#9FD9CC",
    },
    "silver": {
        "sky_top": "#7A8596", "mid": "#343B45", "crease_dark": "#151920", "bot": "#1E232B",
        "rocker_bounce": "#3F4856", "roof": "#495260", "highlight": "#C7D2E0",
        "stripe": "#0E1116", "scoop": "#29303A", "rim": "#DCE4EE",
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


def circle_path(cx: float, cy: float, r: float) -> str:
    return f"M{cx - r:.2f},{cy:.2f} a{r:.2f},{r:.2f} 0 1,0 {2*r:.2f},0 a{r:.2f},{r:.2f} 0 1,0 {-2*r:.2f},0"


def generate_sky_layers():
    for phase, p in PHASES.items():
        cx, cy, r = p["sun_cx"], p["sun_cy"], p["sun_r"]
        hr = p["halo_r"]

        horizon_haze = f"""
            <group android:pivotX="160" android:pivotY="114" android:scaleY="0.34">
                <path android:pathData="{circle_path(160, 114, 154)}">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="radial" android:centerX="160" android:centerY="114" android:gradientRadius="154">
                            <item android:offset="0.0" android:color="{p['haze_in']}" />
                            <item android:offset="0.52" android:color="{p['haze_mid']}" />
                            <item android:offset="1.0" android:color="{p['haze_out']}" />
                        </gradient>
                    </aapt:attr>
                </path>
            </group>
        """

        if p["moon"]:
            hx_m = cx + 0.309 * r
            hy_top = cy - 0.951 * r
            hy_bot = cy + 0.951 * r
            celestial_body = f"""
            <path android:fillColor="#16B8D4F5"
                android:pathData="{circle_path(cx, cy, r)}" />
            <path
                android:fillColor="{p['sun_core']}"
                android:pathData="M{hx_m:.2f},{hy_top:.2f} A{r:.2f},{r:.2f} 0 1,0 {hx_m:.2f},{hy_bot:.2f} A{r*0.86:.2f},{r*0.86:.2f} 0 1,1 {hx_m:.2f},{hy_top:.2f} Z" />
            """
        elif phase == "noon":
            celestial_body = f"""
            <path android:pathData="{circle_path(cx, cy, r * 1.7)}">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="radial" android:centerX="{cx}" android:centerY="{cy}" android:gradientRadius="{r * 1.7:.1f}">
                        <item android:offset="0.0" android:color="#D8FFFFFF" />
                        <item android:offset="0.45" android:color="#68FFFFFF" />
                        <item android:offset="1.0" android:color="#00FFFFFF" />
                    </gradient>
                </aapt:attr>
            </path>
            """
        else:
            celestial_body = f"""
            <path android:pathData="{circle_path(cx, cy, r * 1.15)}">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="radial" android:centerX="{cx}" android:centerY="{cy}" android:gradientRadius="{r * 1.15:.1f}">
                        <item android:offset="0.0" android:color="{p['sun_core']}" />
                        <item android:offset="0.76" android:color="{p['sun_core']}" />
                        <item android:offset="1.0" android:color="#00FFF4D0" />
                    </gradient>
                </aapt:attr>
            </path>
            """

        stars_group = ""
        stars_target = ""
        if p["stars"]:
            stars_bright = [
                (26, 11, 0.85), (74, 8, 0.90), (138, 9, 0.82), (194, 14, 0.78),
                (231, 10, 0.88), (296, 13, 0.80), (108, 17, 0.72), (166, 21, 0.75),
            ]
            stars_mid = [
                (14, 23, 0.58), (47, 19, 0.62), (61, 29, 0.52), (92, 13, 0.60),
                (121, 27, 0.55), (153, 15, 0.58), (182, 26, 0.54), (212, 20, 0.60),
                (278, 22, 0.56), (308, 28, 0.52), (38, 34, 0.48), (144, 33, 0.50),
                (204, 35, 0.48), (288, 36, 0.50),
            ]
            stars_faint = [
                (20, 42, 0.42), (55, 45, 0.38), (84, 39, 0.42), (103, 47, 0.36),
                (132, 44, 0.40), (171, 41, 0.42), (198, 49, 0.36), (225, 44, 0.40),
                (269, 46, 0.38), (302, 43, 0.40), (68, 53, 0.34), (158, 54, 0.34),
                (240, 52, 0.34), (31, 51, 0.35),
            ]
            p_bright = " ".join(circle_path(x, y, sr) for x, y, sr in stars_bright)
            p_mid = " ".join(circle_path(x, y, sr) for x, y, sr in stars_mid)
            p_faint = " ".join(circle_path(x, y, sr) for x, y, sr in stars_faint)
            stars_group = f"""
            <path android:fillColor="#488CB4E0" android:pathData="{p_faint}" />
            <group android:name="stars_a">
                <path android:fillColor="#E0F0F8FF" android:pathData="{p_bright}" />
            </group>
            <group android:name="stars_b">
                <path android:fillColor="#8CB8D8FF" android:pathData="{p_mid}" />
            </group>
            """
            stars_target = """
    <target android:name="stars_a">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="2800"
                android:propertyName="translateY"
                android:repeatCount="infinite"
                android:repeatMode="reverse"
                android:valueFrom="0"
                android:valueTo="0.35"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
    <target android:name="stars_b">
        <aapt:attr name="android:animation">
            <objectAnimator
                android:duration="3700"
                android:propertyName="translateY"
                android:repeatCount="infinite"
                android:repeatMode="reverse"
                android:valueFrom="0.35"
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
            {horizon_haze}
            {stars_group}
            <group android:name="halo_pulse" android:pivotX="{cx}" android:pivotY="{cy}">
                <path android:pathData="{circle_path(cx, cy, hr)}">
                    <aapt:attr name="android:fillColor">
                        <gradient
                            android:type="radial"
                            android:centerX="{cx}"
                            android:centerY="{cy}"
                            android:gradientRadius="{hr}">
                            <item android:offset="0.0" android:color="{p['halo_s0']}" />
                            <item android:offset="0.32" android:color="{p['halo_s1']}" />
                            <item android:offset="0.68" android:color="{p['halo_s2']}" />
                            <item android:offset="1.0" android:color="{p['halo_s3']}" />
                        </gradient>
                    </aapt:attr>
                </path>
            </group>
            {celestial_body}
        </vector>
    </aapt:attr>

    <target android:name="halo_pulse">
        <aapt:attr name="android:animation">
            <set android:ordering="together">
                <objectAnimator
                    android:duration="4800"
                    android:propertyName="scaleX"
                    android:repeatCount="infinite"
                    android:repeatMode="reverse"
                    android:valueFrom="0.95"
                    android:valueTo="1.06"
                    android:valueType="floatType" />
                <objectAnimator
                    android:duration="4800"
                    android:propertyName="scaleY"
                    android:repeatCount="infinite"
                    android:repeatMode="reverse"
                    android:valueFrom="0.95"
                    android:valueTo="1.06"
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
    # Soft-bottomed asymmetrical cumulus clouds with gradient-faded upper volume puffs (zero hard internal rim)
    # plus gentle, low-opacity wavy cirrus wisps kept clear of the Noon sun disc.
    def cumulus_cloud(x: float, y: float, sx: float, sy: float, p: dict, variant: int = 0) -> str:
        def pt(lx: float, ly: float) -> str:
            return f"{x + lx * sx:.1f},{y + ly * sy:.1f}"

        if variant == 0:
            body_d = (
                f"M{pt(0, 1.5)} "
                f"C{pt(3, -5.0)} {pt(11, -9.0)} {pt(19, -6.5)} "
                f"C{pt(24, -15.5)} {pt(37, -17.5)} {pt(45, -11.5)} "
                f"C{pt(51, -23.5)} {pt(69, -25.0)} {pt(76, -13.5)} "
                f"C{pt(83, -16.5)} {pt(92, -11.0)} {pt(94, -4.5)} "
                f"C{pt(99, -3.5)} {pt(102, 0.5)} {pt(99, 3.0)} "
                f"C{pt(82, 4.5)} {pt(62, 3.2)} {pt(44, 4.2)} "
                f"C{pt(26, 4.8)} {pt(10, 3.8)} {pt(0, 1.5)} Z"
            )
            puff_hi_d = (
                f"M{pt(22, -7.0)} "
                f"C{pt(27, -14.2)} {pt(38, -15.6)} {pt(44, -10.5)} "
                f"C{pt(51, -21.5)} {pt(68, -23.0)} {pt(74, -12.5)} "
                f"C{pt(81, -14.5)} {pt(88, -10.0)} {pt(89, -5.8)} "
                f"C{pt(78, -8.5)} {pt(68, -6.5)} {pt(59, -9.8)} "
                f"C{pt(48, -7.0)} {pt(35, -8.8)} {pt(22, -7.0)} Z"
            )
        elif variant == 1:
            body_d = (
                f"M{pt(0, 2.0)} "
                f"C{pt(4, -6.0)} {pt(15, -13.5)} {pt(27, -11.0)} "
                f"C{pt(34, -21.0)} {pt(52, -21.5)} {pt(59, -12.0)} "
                f"C{pt(66, -15.0)} {pt(78, -13.0)} {pt(83, -6.5)} "
                f"C{pt(91, -7.0)} {pt(98, -2.5)} {pt(100, 2.2)} "
                f"C{pt(84, 4.2)} {pt(60, 3.5)} {pt(38, 4.5)} "
                f"C{pt(20, 4.6)} {pt(8, 3.8)} {pt(0, 2.0)} Z"
            )
            puff_hi_d = (
                f"M{pt(14, -7.5)} "
                f"C{pt(19, -12.5)} {pt(28, -12.0)} {pt(33, -9.8)} "
                f"C{pt(37, -19.2)} {pt(51, -19.8)} {pt(58, -11.2)} "
                f"C{pt(64, -13.5)} {pt(74, -11.5)} {pt(78, -6.8)} "
                f"C{pt(66, -8.6)} {pt(54, -7.5)} {pt(43, -9.5)} "
                f"C{pt(31, -7.2)} {pt(22, -8.5)} {pt(14, -7.5)} Z"
            )
        else:
            body_d = (
                f"M{pt(0, 1.8)} "
                f"C{pt(6, -5.5)} {pt(18, -8.5)} {pt(28, -6.0)} "
                f"C{pt(36, -18.5)} {pt(56, -20.5)} {pt(66, -11.0)} "
                f"C{pt(75, -13.5)} {pt(88, -8.5)} {pt(95, -2.0)} "
                f"C{pt(99, 0.5)} {pt(98, 2.8)} {pt(92, 3.5)} "
                f"C{pt(74, 4.6)} {pt(48, 3.6)} {pt(24, 4.4)} "
                f"C{pt(12, 4.2)} {pt(4, 3.5)} {pt(0, 1.8)} Z"
            )
            puff_hi_d = (
                f"M{pt(28, -6.5)} "
                f"C{pt(37, -16.8)} {pt(55, -18.8)} {pt(65, -10.2)} "
                f"C{pt(73, -11.8)} {pt(83, -8.0)} {pt(86, -4.2)} "
                f"C{pt(72, -6.8)} {pt(58, -6.2)} {pt(46, -8.2)} "
                f"C{pt(37, -6.5)} {pt(32, -7.2)} {pt(28, -6.5)} Z"
            )

        top_y = y - 24.5 * sy
        mid_y = y - 7.0 * sy
        bot_y = y + 4.8 * sy
        return f"""
        <path android:pathData="{body_d}">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="{x + 50*sx:.1f}" android:startY="{top_y:.1f}" android:endX="{x + 50*sx:.1f}" android:endY="{bot_y:.1f}">
                    <item android:offset="0.0" android:color="{p['cloud_top']}" />
                    <item android:offset="0.50" android:color="{p['cloud_mid']}" />
                    <item android:offset="0.78" android:color="{p['cloud_base']}" />
                    <item android:offset="1.0" android:color="{p['cloud_zero']}" />
                </gradient>
            </aapt:attr>
        </path>
        <!-- Soft gradient-dissolved upper volume puff (no hard cap line) -->
        <path android:pathData="{puff_hi_d}">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="{x + 50*sx:.1f}" android:startY="{top_y:.1f}" android:endX="{x + 50*sx:.1f}" android:endY="{mid_y:.1f}">
                    <item android:offset="0.0" android:color="{p['cloud_rim_top']}" />
                    <item android:offset="1.0" android:color="{p['cloud_rim_bot']}" />
                </gradient>
            </aapt:attr>
        </path>
        """

    def cirrus_wisp(x: float, y: float, w: float, h: float, color: str) -> str:
        # Gently arched, tapered high-altitude cirrus wisp (never looks like a flat straight scratch)
        return (
            f'<path android:fillColor="{color}" '
            f'android:pathData="M{x:.1f},{y:.1f} '
            f'C{x+w*0.25:.1f},{y-h*1.3:.1f} {x+w*0.62:.1f},{y-h*1.6:.1f} {x+w:.1f},{y-h*0.35:.1f} '
            f'C{x+w*0.72:.1f},{y-h*0.15:.1f} {x+w*0.35:.1f},{y+h*0.20:.1f} {x:.1f},{y:.1f} Z" />'
        )

    def cloud_tile(dx: int, p: dict) -> str:
        cirrus = (
            cirrus_wisp(18 + dx, 20, 42, 1.8, p["cirrus"])
            + cirrus_wisp(78 + dx, 16, 28, 1.3, p["cirrus"])
            + cirrus_wisp(222 + dx, 22, 46, 1.7, p["cirrus"])
            + cirrus_wisp(276 + dx, 17, 30, 1.2, p["cirrus"])
        )
        cumulus = (
            cumulus_cloud(14 + dx, 44, 0.80, 0.72, p, variant=0)
            + cumulus_cloud(110 + dx, 34, 0.90, 0.76, p, variant=1)
            + cumulus_cloud(222 + dx, 48, 0.68, 0.62, p, variant=2)
        )
        return cirrus + cumulus

    for phase, p in PHASES.items():
        tiles = cloud_tile(0, p) + cloud_tile(320, p)
        for speed, mult in SPEEDS.items():
            dur = int(28000 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <clip-path android:pathData="M0,0 h320 v115 h-320 z" />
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
        city_windows = ""
        if p["city_win"] != "#00FFFFFF":
            win_hi = [
                (118.0, 91.5), (120.5, 95.0), (118.0, 99.0),
                (132.2, 81.0), (134.8, 81.0), (137.4, 84.5), (132.2, 88.0), (134.8, 92.0), (137.4, 96.0),
                (148.5, 86.5), (151.5, 86.5), (154.5, 90.0), (148.5, 94.0), (151.5, 98.0),
                (165.8, 93.5), (168.4, 97.5),
                (251.0, 89.5), (253.8, 93.5), (256.4, 89.5),
                (266.2, 79.5), (269.0, 83.0), (271.8, 79.5), (266.2, 87.0), (271.8, 91.0), (269.0, 95.5),
                (283.2, 87.5), (285.8, 91.5), (283.2, 96.0),
            ]
            win_dim = [
                (120.5, 91.5), (123.0, 97.0), (137.4, 81.0), (134.8, 88.0), (132.2, 96.0),
                (154.5, 86.5), (151.5, 90.0), (157.0, 94.0), (168.4, 93.5), (171.0, 97.5),
                (253.8, 89.5), (251.0, 97.5), (269.0, 79.5), (266.2, 91.0), (274.2, 87.0),
                (285.8, 87.5), (288.4, 93.5),
            ]
            wh = " ".join(f"M{wx+dx:.1f},{wy:.1f} h0.95 v1.15 h-0.95 z" for wx, wy in win_hi)
            wd = " ".join(f"M{wx+dx:.1f},{wy:.1f} h0.95 v1.15 h-0.95 z" for wx, wy in win_dim)
            city_windows = (
                f'<path android:fillColor="{p["city_win"]}" android:pathData="{wh}" />'
                f'<path android:fillColor="{p["city_win"]}" android:fillAlpha="0.45" android:pathData="{wd}" />'
            )

        far_hill = (
            f"M{0+dx},114 L{0+dx},92 "
            f"C{16+dx},86 {34+dx},71 {52+dx},68 "
            f"C{68+dx},66 {80+dx},84 {98+dx},86 "
            f"C{114+dx},88 {124+dx},77 {140+dx},77 "
            f"C{156+dx},77 {168+dx},67 {182+dx},68 "
            f"C{198+dx},69 {214+dx},87 {232+dx},88 "
            f"C{248+dx},89 {258+dx},72 {272+dx},71 "
            f"C{288+dx},70 {304+dx},86 {320+dx},92 L{320+dx},114 Z"
        )
        near_hill = (
            f"M{0+dx},114 L{0+dx},102 "
            f"C{20+dx},97 {36+dx},92 {54+dx},95 "
            f"C{72+dx},98 {92+dx},104 {110+dx},103 "
            f"C{132+dx},101 {154+dx},93 {176+dx},95 "
            f"C{196+dx},97 {214+dx},104 {234+dx},101 "
            f"C{256+dx},97 {274+dx},91 {294+dx},96 "
            f"C{306+dx},99 {314+dx},101 {320+dx},102 L{320+dx},114 Z"
        )

        # Distant secondary background city towers (depth layer)
        city_far_d = (
            f"M{106+dx},114 v-20 h11 v20 z "
            f"M{123+dx},114 v-30 h10 v30 z "
            f"M{155+dx},114 v-28 h11 v28 z "
            f"M{241+dx},114 v-22 h10 v22 z "
            f"M{257+dx},114 v-32 h10 v32 z "
            f"M{288+dx},114 v-24 h10 v24 z"
        )
        # Main stepped coastal skyline with atmospheric vertical haze gradient
        city_main_d = (
            f"M{116+dx},114 v-25 h3 v-2 h4 v2 h3 v25 z "
            f"M{129+dx},114 v-35 h2.5 v-4 h5 v-2 h1.5 v2 h2 v4 h2 v35 z "
            f"M{134.8+dx},73 v-5.5 h0.7 v5.5 z "
            f"M{144+dx},114 v-20 h3 v-10 h10 v4 h3 v26 z "
            f"M{163+dx},114 v-23 h5 v-2 h5 v25 z "
            f"M{175+dx},114 v-16 h9 v16 z "
            f"M{248+dx},114 v-27 h4 v-2 h6 v2 h3 v27 z "
            f"M{263+dx},114 v-37 h3 v-3.5 h6 v3.5 h3 v37 z "
            f"M{268.6+dx},73.5 v-5 h0.7 v5 z "
            f"M{280+dx},114 v-28 h5 v-3 h4 v3 h3 v28 z "
            f"M{294+dx},114 v-18 h8 v18 z"
        )

        return f"""
        <path android:pathData="{far_hill}">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="0" android:startY="66" android:endX="0" android:endY="114">
                    <item android:offset="0.0" android:color="{p['hill_far_top']}" />
                    <item android:offset="1.0" android:color="{p['hill_far_bot']}" />
                </gradient>
            </aapt:attr>
        </path>

        <!-- Distant hazy background skyline layer for 3D depth -->
        <path android:pathData="{city_far_d}">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="0" android:startY="76" android:endX="0" android:endY="114">
                    <item android:offset="0.0" android:color="{p['city_far_top']}" />
                    <item android:offset="1.0" android:color="{p['city_far_bot']}" />
                </gradient>
            </aapt:attr>
        </path>

        <!-- Main stepped skyline with vertical atmospheric perspective gradient -->
        <path android:pathData="{city_main_d}">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="0" android:startY="68" android:endX="0" android:endY="114">
                    <item android:offset="0.0" android:color="{p['city_top']}" />
                    <item android:offset="1.0" android:color="{p['city_bot']}" />
                </gradient>
            </aapt:attr>
        </path>
        {city_windows}

        <path android:pathData="{near_hill}">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="0" android:startY="91" android:endX="0" android:endY="114">
                    <item android:offset="0.0" android:color="{p['hill_near_top']}" />
                    <item android:offset="1.0" android:color="{p['hill_near_bot']}" />
                </gradient>
            </aapt:attr>
        </path>
        """

    for phase, p in PHASES.items():
        tiles = hill_tile(0, p) + hill_tile(320, p)
        for speed, mult in SPEEDS.items():
            dur = int(12500 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">
            <clip-path android:pathData="M0,36 h320 v79 h-320 z" />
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
    def palm(x: float, y_base: float, h: float, lean: float, scale: float, p: dict) -> str:
        tx = x + lean
        ty = y_base - h
        mx = x + lean * 0.58
        my = y_base - h * 0.52
        s = scale
        cx, cy = tx + 0.6, ty
        fronds = [
            f"M{cx:.1f},{cy:.1f} Q{cx-9*s:.1f},{cy-5.5*s:.1f} {cx-17.5*s:.1f},{cy+5.5*s:.1f} Q{cx-8.5*s:.1f},{cy-1.8*s:.1f} {cx:.1f},{cy+1.0:.1f} Z",
            f"M{cx:.1f},{cy:.1f} Q{cx-8*s:.1f},{cy-10.5*s:.1f} {cx-14.5*s:.1f},{cy-2.5*s:.1f} Q{cx-6.5*s:.1f},{cy-6.2*s:.1f} {cx:.1f},{cy+0.8:.1f} Z",
            f"M{cx:.1f},{cy:.1f} Q{cx-3.5*s:.1f},{cy-12.5*s:.1f} {cx-7.5*s:.1f},{cy-10.0*s:.1f} Q{cx-2.5*s:.1f},{cy-7.5*s:.1f} {cx:.1f},{cy+0.8:.1f} Z",
            f"M{cx:.1f},{cy:.1f} Q{cx+4.5*s:.1f},{cy-12.0*s:.1f} {cx+11.0*s:.1f},{cy-7.5*s:.1f} Q{cx+4.5*s:.1f},{cy-6.8*s:.1f} {cx:.1f},{cy+0.8:.1f} Z",
            f"M{cx:.1f},{cy:.1f} Q{cx+10.5*s:.1f},{cy-8.5*s:.1f} {cx+17.0*s:.1f},{cy+0.5*s:.1f} Q{cx+9.0*s:.1f},{cy-3.8*s:.1f} {cx:.1f},{cy+1.0:.1f} Z",
            f"M{cx:.1f},{cy+0.5:.1f} Q{cx+11.5*s:.1f},{cy-2.5*s:.1f} {cx+18.5*s:.1f},{cy+8.5*s:.1f} Q{cx+9.5*s:.1f},{cy+0.8*s:.1f} {cx:.1f},{cy+1.4:.1f} Z",
            f"M{cx:.1f},{cy+0.8:.1f} Q{cx+7.5*s:.1f},{cy+3.5*s:.1f} {cx+11.5*s:.1f},{cy+12.0*s:.1f} Q{cx+5.5*s:.1f},{cy+4.8*s:.1f} {cx:.1f},{cy+1.8:.1f} Z",
            f"M{cx:.1f},{cy+0.8:.1f} Q{cx-7.0*s:.1f},{cy+3.8*s:.1f} {cx-11.0*s:.1f},{cy+11.5*s:.1f} Q{cx-5.2*s:.1f},{cy+4.6*s:.1f} {cx:.1f},{cy+1.8:.1f} Z",
        ]
        fronds_d = " ".join(fronds)
        return f"""
        <path android:fillColor="{p['palm_trunk']}"
            android:pathData="M{x:.1f},{y_base:.1f} Q{mx:.1f},{my:.1f} {tx:.1f},{ty:.1f} L{tx+1.1:.1f},{ty:.1f} Q{mx+1.8:.1f},{my:.1f} {x+2.4:.1f},{y_base:.1f} Z" />
        <path android:fillColor="{p['palm_leaf']}" android:pathData="{fronds_d}" />
        """

    def lamp(x: float, p: dict) -> str:
        hx = x + 10.2
        hy = 64.2
        glow = ""
        if p["lamp_on"]:
            glow = f"""
            <group android:pivotX="{hx:.1f}" android:pivotY="{hy + 22:.1f}" android:scaleX="0.72" android:scaleY="1.15">
                <path android:pathData="{circle_path(hx, hy + 22, 32)}">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="radial" android:centerX="{hx:.1f}" android:centerY="{hy + 12:.1f}" android:gradientRadius="32">
                            <item android:offset="0.0" android:color="{p['lamp_mid']}" />
                            <item android:offset="0.35" android:color="{p['lamp_soft']}" />
                            <item android:offset="0.75" android:color="{p['lamp_out']}" />
                            <item android:offset="1.0" android:color="{p['lamp_out']}" />
                        </gradient>
                    </aapt:attr>
                </path>
            </group>
            <path android:pathData="{circle_path(hx, hy + 1.5, 13)}">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="radial" android:centerX="{hx:.1f}" android:centerY="{hy + 1.0:.1f}" android:gradientRadius="13">
                        <item android:offset="0.0" android:color="{p['lamp_core']}" />
                        <item android:offset="0.28" android:color="{p['lamp_mid']}" />
                        <item android:offset="0.65" android:color="{p['lamp_soft']}" />
                        <item android:offset="1.0" android:color="{p['lamp_out']}" />
                    </gradient>
                </aapt:attr>
            </path>
            <group android:pivotX="{hx:.1f}" android:pivotY="120.5" android:scaleY="0.17">
                <path android:pathData="{circle_path(hx, 120.5, 30)}">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="radial" android:centerX="{hx:.1f}" android:centerY="120.5" android:gradientRadius="30">
                            <item android:offset="0.0" android:color="{p['lamp_pool_in']}" />
                            <item android:offset="0.45" android:color="{p['lamp_pool_mid']}" />
                            <item android:offset="1.0" android:color="{p['lamp_out']}" />
                        </gradient>
                    </aapt:attr>
                </path>
            </group>
            """
        return f"""
        {glow}
        <path android:fillColor="{p['pole']}"
            android:pathData="M{x:.1f},114 L{x+0.3:.1f},69 Q{x+0.4:.1f},61.5 {x+8.8:.1f},61.5 L{x+11.6:.1f},62.4 L{x+11.2:.1f},63.6 L{x+8.6:.1f},62.9 Q{x+1.7:.1f},63.1 {x+1.6:.1f},69 L{x+1.8:.1f},114 Z" />
        <path android:fillColor="{p['pole']}"
            android:pathData="M{x+7.8:.1f},62.4 L{x+12.4:.1f},63.0 L{x+12.0:.1f},64.2 L{x+7.6:.1f},63.6 Z" />
        <path android:fillColor="{p['lamp_head']}"
            android:pathData="M{x+8.4:.1f},63.5 L{x+11.8:.1f},63.9 L{x+11.5:.1f},64.8 L{x+8.2:.1f},64.4 Z" />
        """

    def roadside_tile(dx: int, p: dict) -> str:
        posts = " ".join(f"M{10 + i*32 + dx},111.5 h1.0 v3.0 h-1.0 z" for i in range(10))
        rail = f"""
        <path android:fillColor="{p['guard_post']}" android:fillAlpha="0.82" android:pathData="{posts}" />
        <path android:fillColor="{p['guardrail']}" android:fillAlpha="0.72" android:pathData="M{dx},111.6 h320 v1.2 h-320 z" />
        """
        return (
            palm(22 + dx, 114, 41, 4.5, 0.96, p)
            + lamp(84 + dx, p)
            + palm(148 + dx, 114, 33, -3.0, 0.84, p)
            + palm(178 + dx, 114, 46, 5.2, 1.02, p)
            + lamp(244 + dx, p)
            + palm(296 + dx, 114, 37, -2.5, 0.90, p)
            + rail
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
            <clip-path android:pathData="M0,38 h320 v92 h-320 z" />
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
    def road_stripes(dx: int, stripe_color: str, fog_color: str, sheen_color: str) -> str:
        dashes = " ".join(
            f"M{14 + i*64 + dx},126.2 h26 v1.4 h-26 z" for i in range(5)
        )
        streaks = " ".join(
            f"M{20 + i*80 + dx},120.0 h34 v0.7 h-34 z M{56 + i*80 + dx},133.5 h26 v0.7 h-26 z"
            for i in range(4)
        )
        return f"""
        <path android:fillColor="{fog_color}" android:pathData="M{dx},116.2 h320 v0.75 h-320 z" />
        <path android:fillColor="{sheen_color}" android:pathData="{streaks}" />
        <path android:fillColor="{stripe_color}" android:fillAlpha="0.86" android:pathData="{dashes}" />
        """

    for phase, p in PHASES.items():
        sh = p["shoulder"]
        sh_z = "#00" + sh[1:]
        bands = p["asphalt_bands"]
        # 5 smoothly stepped asphalt bands for continuous perspective depth + feathered edges
        band_specs = [
            (116.5, 5.2, bands[0]),
            (121.6, 5.4, bands[1]),
            (126.9, 5.6, bands[2]),
            (132.4, 5.8, bands[3]),
            (138.1, 4.9, bands[4]),
        ]
        band_xml = []
        for by, bh, col in band_specs:
            cz = "#00" + col[1:]
            ym = by + bh * 0.5
            band_xml.append(f"""
            <path android:pathData="M0,{by:.1f} h320 v{bh:.1f} h-320 z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="0" android:startY="{ym:.1f}" android:endX="320" android:endY="{ym:.1f}">
                        <item android:offset="0.0" android:color="{cz}" />
                        <item android:offset="0.035" android:color="{col}" />
                        <item android:offset="0.965" android:color="{col}" />
                        <item android:offset="1.0" android:color="{cz}" />
                    </gradient>
                </aapt:attr>
            </path>
            """)
        asphalt_plane = "".join(band_xml)

        stripes = (
            road_stripes(0, p["stripe"], p["fog_line"], p["sheen"])
            + road_stripes(320, p["stripe"], p["fog_line"], p["sheen"])
        )

        for speed, mult in SPEEDS.items():
            dur = int(1200 * mult)
            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">

            <path android:pathData="M0,114 h320 v2.6 h-320 z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="0" android:startY="115" android:endX="320" android:endY="115">
                        <item android:offset="0.0" android:color="{sh_z}" />
                        <item android:offset="0.035" android:color="{sh}" />
                        <item android:offset="0.965" android:color="{sh}" />
                        <item android:offset="1.0" android:color="{sh_z}" />
                    </gradient>
                </aapt:attr>
            </path>
            {asphalt_plane}

            <clip-path android:pathData="M0,113 h320 v29 h-320 z" />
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
    # 100% dissolved volumetric lighting: extended Night headlight throw, rearward-aligned taillight bloom,
    # and subtle red rear asphalt reflection pool at Night.
    for phase in ("morning", "noon", "sunset", "night"):
        if phase == "noon":
            light_paths = "<!-- Daytime: headlights and taillights OFF -->"
        elif phase == "morning":
            light_paths = f"""
                <path android:pathData="{circle_path(217.5, 107.6, 5.0)}">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="radial" android:centerX="217.5" android:centerY="107.6" android:gradientRadius="5.0">
                            <item android:offset="0.0" android:color="#36FFF8E0" />
                            <item android:offset="1.0" android:color="#00FFF8E0" />
                        </gradient>
                    </aapt:attr>
                </path>
            """
        else:
            if phase == "sunset":
                hl_core, hl_mid, hl_soft, hl_zero = "#62FFF4C4", "#28FFE494", "#0CFFE494", "#00FFE494"
                pool_in, pool_mid = "#24FFE494", "#0BFFE494"
                tl_core, tl_mid, tl_zero, tl_pool = "#46FF352B", "#18FF352B", "#00FF352B", "#12FF352B"
                outer_r, inner_r, pool_r = 62, 44, 48
            else:  # night
                hl_core, hl_mid, hl_soft, hl_zero = "#98FFFBE0", "#46FFF2B8", "#18FFF2B8", "#00FFF2B8"
                pool_in, pool_mid = "#3EFFF2B8", "#16FFF2B8"
                tl_core, tl_mid, tl_zero, tl_pool = "#6EFF2828", "#26FF2828", "#00FF2828", "#24FF2828"
                outer_r, inner_r, pool_r = 74, 52, 58

            light_paths = f"""
                <!-- 1. Extended dissolved outer headlight atmospheric scatter -->
                <group android:pivotX="268" android:pivotY="115.0" android:rotation="4" android:scaleY="0.30">
                    <path android:pathData="{circle_path(268, 115.0, outer_r)}">
                        <aapt:attr name="android:fillColor">
                            <gradient android:type="radial" android:centerX="232" android:centerY="112.0" android:gradientRadius="{outer_r}">
                                <item android:offset="0.0" android:color="{hl_mid}" />
                                <item android:offset="0.40" android:color="{hl_soft}" />
                                <item android:offset="0.86" android:color="{hl_zero}" />
                                <item android:offset="1.0" android:color="{hl_zero}" />
                            </gradient>
                        </aapt:attr>
                    </path>
                </group>
                <!-- 2. Focused inner forward beam wash -->
                <group android:pivotX="254" android:pivotY="112.0" android:rotation="3" android:scaleY="0.19">
                    <path android:pathData="{circle_path(254, 112.0, inner_r)}">
                        <aapt:attr name="android:fillColor">
                            <gradient android:type="radial" android:centerX="224" android:centerY="110.2" android:gradientRadius="{inner_r}">
                                <item android:offset="0.0" android:color="{hl_core}" />
                                <item android:offset="0.36" android:color="{hl_mid}" />
                                <item android:offset="0.74" android:color="{hl_soft}" />
                                <item android:offset="1.0" android:color="{hl_zero}" />
                            </gradient>
                        </aapt:attr>
                    </path>
                </group>
                <!-- 3. Extended feathered headlight reflection pool on asphalt ahead -->
                <group android:pivotX="264" android:pivotY="130.5" android:scaleY="0.13">
                    <path android:pathData="{circle_path(264, 130.5, pool_r)}">
                        <aapt:attr name="android:fillColor">
                            <gradient android:type="radial" android:centerX="250" android:centerY="130.5" android:gradientRadius="{pool_r}">
                                <item android:offset="0.0" android:color="{pool_in}" />
                                <item android:offset="0.52" android:color="{pool_mid}" />
                                <item android:offset="1.0" android:color="{hl_zero}" />
                            </gradient>
                        </aapt:attr>
                    </path>
                </group>
                <!-- 4. Soft radial headlamp lens bloom -->
                <path android:pathData="{circle_path(217.5, 107.6, 9.5)}">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="radial" android:centerX="217.5" android:centerY="107.6" android:gradientRadius="9.5">
                            <item android:offset="0.0" android:color="{hl_core}" />
                            <item android:offset="0.42" android:color="{hl_mid}" />
                            <item android:offset="1.0" android:color="{hl_zero}" />
                        </gradient>
                    </aapt:attr>
                </path>

                <!-- 5. Rearward-shifted dissolved taillight trail (no forward bleed onto quarter panel) -->
                <group android:pivotX="61" android:pivotY="109.0" android:scaleY="0.25">
                    <path android:pathData="{circle_path(61, 109.0, 28)}">
                        <aapt:attr name="android:fillColor">
                            <gradient android:type="radial" android:centerX="74" android:centerY="109.0" android:gradientRadius="28">
                                <item android:offset="0.0" android:color="{tl_mid}" />
                                <item android:offset="0.50" android:color="{tl_mid}" />
                                <item android:offset="1.0" android:color="{tl_zero}" />
                            </gradient>
                        </aapt:attr>
                    </path>
                </group>
                <!-- 6. Soft radial rear taillight lens bloom -->
                <path android:pathData="{circle_path(75.5, 108.2, 9.0)}">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="radial" android:centerX="75.5" android:centerY="108.2" android:gradientRadius="9.0">
                            <item android:offset="0.0" android:color="{tl_core}" />
                            <item android:offset="0.45" android:color="{tl_mid}" />
                            <item android:offset="1.0" android:color="{tl_zero}" />
                        </gradient>
                    </aapt:attr>
                </path>
                <!-- 7. Subtle red taillight reflection pool on rear asphalt -->
                <group android:pivotX="64" android:pivotY="130.5" android:scaleY="0.12">
                    <path android:pathData="{circle_path(64, 130.5, 24)}">
                        <aapt:attr name="android:fillColor">
                            <gradient android:type="radial" android:centerX="68" android:centerY="130.5" android:gradientRadius="24">
                                <item android:offset="0.0" android:color="{tl_pool}" />
                                <item android:offset="1.0" android:color="{tl_zero}" />
                            </gradient>
                        </aapt:attr>
                    </path>
                </group>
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
            <group android:name="beam_vibe">
                {light_paths}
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
                android:valueTo="-0.55"
                android:valueType="floatType" />
        </aapt:attr>
    </target>
</animated-vector>
"""
        dname = f"avd_lights_{phase}"
        write_xml(DRAWABLE_DIR / f"{dname}.xml", avd)
        write_layer_layout(f"layer_lights_{phase}", dname)


def build_5_spoke_paths(cx: float, cy: float, r_in: float, r_out: float, w_in: float, w_out: float):
    """Build exact 5-fold radially symmetric Torq-Thrust spokes (72 deg apart)."""
    main_parts = []
    lug_parts = []
    for i in range(5):
        ang = math.radians(i * 72.0 - 90.0)
        ca, sa = math.cos(ang), math.sin(ang)
        px, py = -sa, ca

        x1, y1 = cx + ca * r_in + px * w_in, cy + sa * r_in + py * w_in
        x2, y2 = cx + ca * r_out + px * w_out, cy + sa * r_out + py * w_out
        x3, y3 = cx + ca * r_out - px * w_out, cy + sa * r_out - py * w_out
        x4, y4 = cx + ca * r_in - px * w_in, cy + sa * r_in - py * w_in
        main_parts.append(f"M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} L{x3:.2f},{y3:.2f} L{x4:.2f},{y4:.2f} Z")

        lx, ly = cx + ca * 1.65, cy + sa * 1.65
        lug_parts.append(circle_path(lx, ly, 0.38))

    return " ".join(main_parts), " ".join(lug_parts)


def generate_charger_layers():
    def static_brake_assembly(cx: float, cy: float, caliper_side: int) -> str:
        if caliper_side < 0:
            cal_path = f"M{cx-5.5:.1f},{cy-2.6:.1f} L{cx-3.6:.1f},{cy-4.8:.1f} L{cx-2.5:.1f},{cy-3.7:.1f} L{cx-4.3:.1f},{cy-1.6:.1f} Z"
        else:
            cal_path = f"M{cx+3.6:.1f},{cy-4.8:.1f} L{cx+5.5:.1f},{cy-2.6:.1f} L{cx+4.3:.1f},{cy-1.6:.1f} L{cx+2.5:.1f},{cy-3.7:.1f} Z"
        return f"""
        <path android:fillColor="#0A0D12" android:pathData="{circle_path(cx, cy, 8.2)}" />
        <path android:fillColor="#343D4B" android:pathData="{circle_path(cx, cy, 6.0)}" />
        <path android:fillColor="#4E596A" android:fillAlpha="0.50" android:pathData="{circle_path(cx, cy, 4.9)}" />
        <path android:fillColor="#161B24" android:pathData="{circle_path(cx, cy, 3.1)}" />
        <path android:fillColor="#991B1B" android:pathData="{cal_path}" />
        """

    def wheel_group(name: str, cx: float, cy: float) -> str:
        spokes_bevel, _ = build_5_spoke_paths(cx, cy, 2.2, 7.6, 1.32, 0.92)
        spokes_face, _ = build_5_spoke_paths(cx, cy, 2.2, 7.5, 0.90, 0.58)
        spokes_ridge, lugs = build_5_spoke_paths(cx, cy, 2.5, 7.3, 0.32, 0.22)
        return f"""
        <group android:name="{name}" android:pivotX="{cx}" android:pivotY="{cy}">
            <path android:fillColor="#0B0D12"
                android:pathData="{circle_path(cx, cy, 13.2)} M{cx-8.4:.2f},{cy:.2f} a8.4,8.4 0 1,1 16.8,0 a8.4,8.4 0 1,1 -16.8,0"
                android:fillType="evenOdd" />
            <path android:fillColor="#191D26"
                android:pathData="{circle_path(cx, cy, 10.9)} M{cx-9.5:.2f},{cy:.2f} a9.5,9.5 0 1,1 19.0,0 a9.5,9.5 0 1,1 -19.0,0"
                android:fillType="evenOdd" />
            <path android:fillColor="#94A3B8" android:fillAlpha="0.20"
                android:pathData="M{cx-6.8:.1f},{cy-8.2:.1f} L{cx-2.4:.1f},{cy-10.2:.1f} L{cx-2.0:.1f},{cy-9.4:.1f} L{cx-6.4:.1f},{cy-7.4:.1f} Z
                                  M{cx+2.4:.1f},{cy+10.2:.1f} L{cx+6.8:.1f},{cy+8.2:.1f} L{cx+6.4:.1f},{cy+7.4:.1f} L{cx+2.0:.1f},{cy+9.4:.1f} Z" />
            <path android:fillColor="#9AA6B5"
                android:pathData="{circle_path(cx, cy, 8.65)} M{cx-7.35:.2f},{cy:.2f} a7.35,7.35 0 1,1 14.7,0 a7.35,7.35 0 1,1 -14.7,0"
                android:fillType="evenOdd" />
            <path android:fillColor="#475569"
                android:pathData="{circle_path(cx, cy, 7.65)} M{cx-7.0:.2f},{cy:.2f} a7.0,7.0 0 1,1 14.0,0 a7.0,7.0 0 1,1 -14.0,0"
                android:fillType="evenOdd" />
            <path android:fillColor="#3B4758" android:pathData="{spokes_bevel}" />
            <path android:fillColor="#7F8C9D" android:pathData="{spokes_face}" />
            <path android:fillColor="#B2BECB" android:fillAlpha="0.80" android:pathData="{spokes_ridge}" />
            <path android:fillColor="#64748B" android:pathData="{circle_path(cx, cy, 2.5)}" />
            <path android:fillColor="#94A3B8" android:pathData="{circle_path(cx, cy, 1.3)}" />
            <path android:fillColor="#1E293B" android:pathData="{lugs}" />
        </group>
        """

    def fender_wheel_shadow(cx: float, cy: float) -> str:
        # Static ambient overhang shadow cast by the fender arch onto the upper tire & rim
        return f"""
        <path android:pathData="M{cx-13.2:.1f},{cy:.1f} a13.2,13.2 0 0,1 26.4,0 L{cx+13.2:.1f},{cy-4.0:.1f} L{cx-13.2:.1f},{cy-4.0:.1f} Z">
            <aapt:attr name="android:fillColor">
                <gradient android:type="linear" android:startX="{cx:.1f}" android:startY="{cy-13.2:.1f}" android:endX="{cx:.1f}" android:endY="{cy-2.5:.1f}">
                    <item android:offset="0.0" android:color="#7A000000" />
                    <item android:offset="0.55" android:color="#2E000000" />
                    <item android:offset="1.0" android:color="#00000000" />
                </gradient>
            </aapt:attr>
        </path>
        """

    for color_key, c in CAR_COLORS.items():
        for speed, mult in SPEEDS.items():
            wheel_dur = int(420 * mult)
            bounce_dur = int(155 * mult)
            puff_dur = int(700 * mult)

            avd = f"""<?xml version="1.0" encoding="utf-8"?>
<animated-vector xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:aapt="http://schemas.android.com/aapt">
    <aapt:attr name="android:drawable">
        <vector
            android:width="320dp"
            android:height="150dp"
            android:viewportWidth="320"
            android:viewportHeight="150">

            <!-- Broad soft ambient underbody shadow -->
            <path android:pathData="M68,131.5 C68,127.8 104,126.2 149,126.2 C194,126.2 226,127.8 226,131.5 C226,135.0 194,137.0 149,137.0 C104,137.0 68,135.0 68,131.5 Z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="68" android:startY="131.5" android:endX="226" android:endY="131.5">
                        <item android:offset="0.0" android:color="#00000000" />
                        <item android:offset="0.14" android:color="#9C000000" />
                        <item android:offset="0.86" android:color="#9C000000" />
                        <item android:offset="1.0" android:color="#00000000" />
                    </gradient>
                </aapt:attr>
            </path>
            <!-- Tight, ultra-dark tire & chassis contact occlusion shadow -->
            <path android:pathData="M82,132.8 C82,130.8 112,130.2 149,130.2 C186,130.2 214,130.8 214,132.8 C214,134.5 186,135.0 149,135.0 C112,135.0 82,134.5 82,132.8 Z">
                <aapt:attr name="android:fillColor">
                    <gradient android:type="linear" android:startX="82" android:startY="132.8" android:endX="214" android:endY="132.8">
                        <item android:offset="0.0" android:color="#00000000" />
                        <item android:offset="0.10" android:color="#EB000000" />
                        <item android:offset="0.90" android:color="#EB000000" />
                        <item android:offset="1.0" android:color="#00000000" />
                    </gradient>
                </aapt:attr>
            </path>

            <group android:name="exhaust_1" />
            <group android:name="exhaust_2" />

            <!-- Sculpted 1969 Ford Mustang Fastback body with V8 idle rumble -->
            <group android:name="charger_body">
                <!-- Low-profile, smoothly tapered Mach 1 Shaker / cowl hood scoop -->
                <path android:fillColor="{c['scoop']}"
                    android:pathData="M168.5,100.3 C176.0,98.6 184.5,98.1 193.0,98.5 L194.2,99.6 L193.5,100.8 L168.0,100.9 Z" />
                <path android:fillColor="{c['rim']}" android:fillAlpha="0.34"
                    android:pathData="M169.5,100.2 C176.2,98.8 184.2,98.3 192.4,98.6 L184.0,99.0 C176.8,99.2 172.2,99.9 169.5,100.4 Z" />
                <path android:fillColor="#05070A"
                    android:pathData="M192.0,98.8 L193.8,99.3 L193.4,100.6 L191.8,100.6 Z" />

                <!-- Lower, flatter 1969 Fastback roofline sweeping cleanly into rear ducktail spoiler -->
                <path android:pathData="M77.6,100.2 L84.8,100.8 C100.5,94.6 115.5,88.4 129.0,87.8 L148.5,87.8 C156.2,88.2 162.8,93.2 169.8,99.8 L82.0,103.8 L77.0,101.4 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="126" android:startY="87.8" android:endX="126" android:endY="103.8">
                            <item android:offset="0.0" android:color="{c['sky_top']}" />
                            <item android:offset="0.46" android:color="{c['roof']}" />
                            <item android:offset="1.0" android:color="{c['mid']}" />
                        </gradient>
                    </aapt:attr>
                </path>

                <!-- Crisp top-edge clearcoat rim highlight along roofline + ducktail -->
                <path android:fillColor="{c['rim']}" android:fillAlpha="0.48"
                    android:pathData="M77.6,100.2 L84.8,100.7 C100.5,94.5 115.5,88.3 129.0,87.7 L148.5,87.7 C156.0,88.1 162.2,92.6 168.6,99.0 L167.8,99.5 C161.6,93.4 155.6,89.0 148.3,88.5 L129.2,88.5 C116.0,89.1 101.2,95.2 85.2,101.4 L77.5,100.9 Z" />

                <!-- Thick 1969 C-pillar sail panel with recessed matte-black slatted quarter louver -->
                <path android:fillColor="#080B10"
                    android:pathData="M96.2,98.6 C103.0,95.6 109.2,92.8 114.6,91.4 L112.4,98.8 Z" />
                <path android:fillColor="{c['roof']}"
                    android:pathData="M98.4,97.6 L113.8,92.4 L113.5,93.3 L98.1,98.4 Z
                                      M101.2,98.2 L113.2,94.3 L112.9,95.2 L100.9,99.0 Z
                                      M104.5,98.6 L112.6,96.2 L112.4,97.0 L104.3,99.3 Z" />

                <!-- Curved tinted side glass with subtle interior seat silhouette -->
                <path android:pathData="M117.2,99.5 C121.0,94.8 125.8,90.6 131.2,90.1 L148.2,90.1 C154.2,90.4 159.5,94.2 164.6,99.3 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="140" android:startY="90" android:endX="140" android:endY="99.6">
                            <item android:offset="0.0" android:color="#080E18" />
                            <item android:offset="0.55" android:color="#132030" />
                            <item android:offset="1.0" android:color="#1E3046" />
                        </gradient>
                    </aapt:attr>
                </path>
                <!-- Subtle dark cabin seat & steering wheel silhouette inside tinted glass -->
                <path android:fillColor="#05080E" android:fillAlpha="0.55"
                    android:pathData="M138.8,99.2 L141.0,93.2 L144.2,93.4 L143.6,99.2 Z M153.5,99.1 L156.2,94.6 L157.4,95.0 L155.2,99.1 Z" />
                <path android:fillColor="#A5D8FF" android:fillAlpha="0.14"
                    android:pathData="M128.5,90.2 L132.5,90.2 L127.2,99.3 L123.6,99.4 Z M143.2,90.2 L145.8,90.2 L140.8,99.2 L138.4,99.2 Z" />
                <path android:fillColor="#94A3B8" android:fillAlpha="0.82"
                    android:pathData="M138.0,90.1 L139.2,90.1 L136.8,99.3 L135.6,99.3 Z
                                      M116.8,99.4 L164.8,99.0 L164.8,99.7 L116.8,100.1 Z" />

                <!-- Main sculpted 1969 Mustang Fastback body with forward-leaning shark-nose front rake -->
                <path android:pathData="M78.6,103.5 C85,101.6 95,100.4 109,100.0 L167,99.5 C184,99.4 202,100.3 217.8,102.0 L220.0,103.3 L214.8,114.2 L215.8,117.6 L210.8,119.8 L81.4,119.8 L76.8,115.6 L78.2,104.8 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="148" android:startY="99.5" android:endX="148" android:endY="119.8">
                            <item android:offset="0.0" android:color="{c['sky_top']}" />
                            <item android:offset="0.24" android:color="{c['mid']}" />
                            <item android:offset="0.33" android:color="{c['crease_dark']}" />
                            <item android:offset="0.72" android:color="{c['bot']}" />
                            <item android:offset="0.88" android:color="{c['rocker_bounce']}" />
                            <item android:offset="1.0" android:color="{c['stripe']}" />
                        </gradient>
                    </aapt:attr>
                </path>

                <!-- Crisp nose-to-tail horizon clearcoat reflection along upper character crease -->
                <path android:fillColor="{c['highlight']}" android:fillAlpha="0.48"
                    android:pathData="M80.4,104.2 C95,102.0 110,101.0 127,100.8 L167,100.6 L216.6,102.4 L216.2,103.4 L167,101.6 L127,101.8 C110,102.0 95,103.0 80.4,105.1 Z" />

                <!-- Subtle lower fender & door rocker reflection line -->
                <path android:fillColor="{c['highlight']}" android:fillAlpha="0.16"
                    android:pathData="M83,115.2 L209,115.2 L208.5,116.0 L83.5,116.0 Z" />

                <!-- Clean thin door panel seams + sculpted 1969 C-scoop hip vent -->
                <path android:fillColor="{c['stripe']}" android:fillAlpha="0.62"
                    android:pathData="M126.2,101.0 h0.65 v17.4 h-0.65 z M164.2,100.6 h0.65 v17.8 h-0.65 z" />
                <path android:fillColor="{c['stripe']}" android:fillAlpha="0.52"
                    android:pathData="M126.8,106.2 L133.5,106.2 L135.2,111.4 L126.8,111.4 Z" />
                <path android:fillColor="{c['highlight']}" android:fillAlpha="0.28"
                    android:pathData="M127.0,106.5 L133.2,106.5 L134.6,111.0 L133.9,111.0 L132.7,107.1 L127.0,107.1 Z" />

                <!-- Matte-black lower rocker molding -->
                <path android:fillColor="#07090D"
                    android:pathData="M119.5,118.4 L177.5,118.4 L177.5,119.8 L119.5,119.8 Z" />

                <!-- Slim brushed-chrome door handle & aerodynamic bullet side mirror -->
                <path android:fillColor="#CBD5E1"
                    android:pathData="M133.0,103.8 h4.6 v1.1 h-4.6 z" />
                <path android:fillColor="{c['roof']}"
                    android:pathData="M160.2,97.4 C162,96.6 164.5,96.8 165.3,98.0 L164.9,99.0 L160.4,98.8 Z" />
                <path android:fillColor="{c['rim']}" android:fillAlpha="0.45"
                    android:pathData="M160.6,97.4 C162,96.8 164.0,96.9 164.8,97.5 L160.8,97.9 Z" />

                <!-- Forward-raked recessed dark shark-nose grille + glass/chrome headlamp bezel -->
                <path android:fillColor="#05070A"
                    android:pathData="M214.2,102.9 L219.6,103.7 L214.8,113.4 L211.4,112.8 Z" />
                <path android:fillColor="#475569" android:fillAlpha="0.65"
                    android:pathData="M213.4,107.6 L217.8,108.1 L217.5,108.8 L213.1,108.3 Z" />
                <path android:fillColor="#B8C4D4"
                    android:pathData="M215.2,105.0 L218.2,105.5 L216.8,109.2 L214.2,108.8 Z" />
                <path android:fillColor="#E8F0F8" android:fillAlpha="0.75"
                    android:pathData="M215.6,105.4 L217.6,105.8 L217.0,107.3 L215.1,107.0 Z" />

                <!-- Matte-black racing front chin spoiler -->
                <path android:fillColor="#080B10"
                    android:pathData="M207.2,117.6 L218.2,118.4 L217.2,120.4 L206.8,119.8 Z" />

                <!-- Iconic triple-bar Mustang rear taillight (deep ruby automotive lens) -->
                <path android:fillColor="#7F1D1D"
                    android:pathData="M77.4,105.2 L80.8,105.2 L80.5,111.0 L77.0,111.0 Z" />
                <path android:fillColor="#B91C1C" android:fillAlpha="0.85"
                    android:pathData="M77.7,105.8 h2.4 v1.3 h-2.4 z M77.5,108.5 h2.4 v1.3 h-2.4 z" />
                <path android:fillColor="#3B0A0A"
                    android:pathData="M77.3,107.4 h3.4 v0.5 h-3.4 z M77.2,109.7 h3.4 v0.5 h-3.4 z" />

                <!-- Subtle side marker reflectors -->
                <path android:fillColor="#B45309"
                    android:pathData="M206.2,112.0 h3.2 v1.1 h-3.2 z" />
                <path android:fillColor="#991B1B"
                    android:pathData="M82.4,112.0 h3.2 v1.1 h-3.2 z" />

                <!-- Metallic gradient brushed-chrome bumpers + dual exhaust tips -->
                <path android:pathData="M75.4,113.6 L80.4,113.6 L80.4,116.6 L75.2,116.6 Z M213.4,113.5 L218.0,113.5 L217.8,116.0 L213.2,116.0 Z">
                    <aapt:attr name="android:fillColor">
                        <gradient android:type="linear" android:startX="140" android:startY="113.5" android:endX="140" android:endY="116.6">
                            <item android:offset="0.0" android:color="#DCE4EE" />
                            <item android:offset="0.45" android:color="#8C99AA" />
                            <item android:offset="1.0" android:color="#475569" />
                        </gradient>
                    </aapt:attr>
                </path>
                <path android:fillColor="#64748B"
                    android:pathData="M74.4,118.2 h6.8 v1.7 h-6.8 z" />

                <!-- Sculpted fender-arch flare highlights + deep dark wheel wells -->
                <path android:fillColor="{c['highlight']}" android:fillAlpha="0.42"
                    android:pathData="M87.6,120 a16.4,16.4 0 0,1 32.8,0 h-1.3 a15.1,15.1 0 0,0 -30.2,0 z M177.6,120 a16.4,16.4 0 0,1 32.8,0 h-1.3 a15.1,15.1 0 0,0 -30.2,0 z" />
                <path android:fillColor="#040609"
                    android:pathData="M88.9,120 a15.1,15.1 0 0,1 30.2,0 z M178.9,120 a15.1,15.1 0 0,1 30.2,0 z" />
            </group>

            <!-- Static brake rotors & tucked red calipers behind the spinning 5-spoke wheels -->
            {static_brake_assembly(104, 120, -1)}
            {static_brake_assembly(194, 120, 1)}

            <!-- Spinning true 5-spoke radial Torq-Thrust muscle wheels -->
            {wheel_group("wheel_rear", 104, 120)}
            {wheel_group("wheel_front", 194, 120)}

            <!-- Static fender overhang ambient shadow cast onto top of spinning tires -->
            {fender_wheel_shadow(104, 120)}
            {fender_wheel_shadow(194, 120)}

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
                android:valueTo="-0.70"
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
            <objectAnimator
                android:duration="{puff_dur}"
                android:interpolator="@android:interpolator/linear"
                android:propertyName="translateX"
                android:repeatCount="infinite"
                android:repeatMode="restart"
                android:valueFrom="0"
                android:valueTo="-30"
                android:valueType="floatType" />
        </aapt:attr>
    </target>

    <target android:name="exhaust_2">
        <aapt:attr name="android:animation">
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
        (26, 10), (64, 42), (100, 18), (138, 60), (174, 24),
        (210, 52), (248, 12), (284, 48), (40, 92), (82, 110),
        (124, 88), (166, 118), (208, 94), (252, 112), (292, 86),
    ]
    for dy in (0, -150):
        for x, y in coords:
            streaks.append(f"M{x},{y+dy} l-5,14 l1.1,0.4 l5,-14 z")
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
            <clip-path android:pathData="M0,0 h320 v142 h-320 z" />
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
    <path android:fillColor="#0B0F18" android:pathData="M0,0 h108 v108 h-108 z" />
    <path android:fillColor="#1C222D" android:pathData="M0,72 h108 v18 h-108 z" />
    <path android:fillColor="#E6BE5A" android:pathData="M8,80 h20 v2 h-20 z M44,80 h20 v2 h-20 z M80,80 h20 v2 h-20 z" />
    <!-- 1969 Mustang Fastback Z-Black silhouette -->
    <path android:fillColor="#1C212B" android:pathData="M21,54 L38,45 L58,45 L68,54 Z" />
    <path android:fillColor="#0E1016" android:pathData="M18,54 L87,53 L90,59 L87,68 L18,68 Z" />
    <path android:fillColor="#FFFBE0" android:pathData="M86,57 h3 v3.5 h-3 z" />
    <path android:fillColor="#EF4444" android:pathData="M18,57 h3 v4 h-3 z" />
    <path android:fillColor="#111318" android:pathData="M27,68 a7.5,7.5 0 1,0 15,0 a7.5,7.5 0 1,0 -15,0 M66,68 a7.5,7.5 0 1,0 15,0 a7.5,7.5 0 1,0 -15,0" />
    <path android:fillColor="#9AA6B5" android:pathData="M30.5,68 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0 M69.5,68 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0" />
</vector>
"""
    write_xml(DRAWABLE_DIR / "ic_launcher_charger.xml", icon)


def validate_all_xml():
    xml_files = list(RES_DIR.rglob("*.xml"))
    stroke_count = 0
    for f in xml_files:
        text = f.read_text(encoding="utf-8")
        if "strokeColor" in text or "strokeWidth" in text:
            stroke_count += 1
        ET.parse(f)
    assert stroke_count == 0, f"Found stroke attributes in {stroke_count} XML files!"
    print(f"Generated and validated {len(xml_files)} XML resource files successfully (0 stroke attributes).")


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
