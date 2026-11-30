"""Fill the course template (Assignment_3D_motiondata.pptx) with the A3 report.
usage: python build_template.py <pptxlib> <template.pptx> <fig_dir> <out.pptx> [unity_img]"""
import sys, os
sys.path.insert(0, sys.argv[1])
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

TEMPLATE, FIG, OUT = sys.argv[2], sys.argv[3], sys.argv[4]
UNITY_IMG = sys.argv[5] if len(sys.argv) > 5 and os.path.exists(sys.argv[5]) else None

BLUE = RGBColor(0x00, 0x6C, 0xB8)        # template blue
INK = RGBColor(0x1E, 0x29, 0x33)
MUTED = RGBColor(0x5B, 0x68, 0x76)
GRAY = RGBColor(0x8A, 0x94, 0xA0)
ORANGE = RGBColor(0xE0, 0x7B, 0x20)      # "내 후처리" (same as the figures)
TINT = RGBColor(0xF1, 0xF5, 0xFA)
ORANGE_TINT = RGBColor(0xFD, 0xF0, 0xE4)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "맑은 고딕"
REPO = "https://github.com/Minor1111/Sign_Language_AI_ML"

prs = Presentation(TEMPLATE)
slides = list(prs.slides)


def remove(shape):
    el = shape._element
    el.getparent().remove(el)


def shape_named(slide, name):
    return next(sh for sh in slide.shapes if sh.name == name)


def set_text(shape, new):
    """replace text but keep the first run's formatting"""
    p = shape.text_frame.paragraphs[0]
    runs = p.runs
    runs[0].text = new
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def text(slide, x, y, w, h, runs, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, space_after=4):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        parts = para if isinstance(para, list) else [(para, {})]
        for t, o in parts:
            r = p.add_run()
            r.text = t
            r.font.name = FONT
            r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", bold)
            r.font.color.rgb = o.get("color", color)
    return tb


def box(slide, x, y, w, h, fill, radius=0.07):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    s.adjustments[0] = radius
    return s


def badge(slide, x, y, label, fill, size=0.4, fsize=13):
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(size), Inches(size))
    c.fill.solid()
    c.fill.fore_color.rgb = fill
    c.line.fill.background()
    c.shadow.inherit = False
    tf = c.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = FONT
    r.font.size = Pt(fsize)
    r.font.bold = True
    r.font.color.rgb = WHITE


def picture(slide, path, x, y, w=None, h=None):
    kw = {}
    if w:
        kw["width"] = Inches(w)
    if h:
        kw["height"] = Inches(h)
    return slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)


def headline(slide, t):
    text(slide, 0.48, 1.42, 12.3, 0.45, t, size=20, bold=True, color=INK)


def code_note(slide, t):
    text(slide, 0.48, 7.03, 12.3, 0.3, t, size=10, color=MUTED)


def clear_prompts(slide):
    for name in ("TextBox 33", "TextBox 2", "TextBox 3"):
        for sh in list(slide.shapes):
            if sh.name == name:
                remove(sh)


# ---------------------------------------------------------------- 1. title
s = slides[0]
set_text(shape_named(s, "TextBox 10"), "Assignment 03")
text(s, 0.74, 4.42, 9.0, 0.45, "한국수어 3동작(괜찮다 · 미안하다 · 아니다) 영상의 3D 모션 데이터 후처리",
     size=18, color=WHITE)
text(s, 0.74, 5.05, 6.0, 0.4, "20242185 서정원", size=14, color=WHITE)
text(s, 0.74, 5.45, 9.0, 0.4, "GitHub  " + REPO, size=14, color=WHITE)

# ---------------------------------------------------------------- 2. data + problems
s = slides[1]
clear_prompts(s)
headline(s, "상반신 수어 영상에서 생긴 4가지 문제")
text(s, 0.48, 1.95, 12.3, 0.55,
     [[("데이터  ", {"bold": True, "color": BLUE}),
       ("국립국어원 한국수어사전 3개 수어 화면 녹화 (1920×1200, 30fps, 4.3–4.8초)  →  "
        "MediaPipe Pose 3D 33점 + Hands 21점×2 + 2D 좌표 추출", {})]],
     size=12, color=MUTED)
problems = [
    ("수어가 아닌 구간", "녹화의 절반이 차렷 자세", "Okay: 134프레임 중 수어 55프레임"),
    ("몸이 위아래로 뜀", "발이 화면 밖 → 제공된 높이 보정의\n바닥 기준이 매 프레임 흔들림", "엉덩이 2.5–6.3cm, 끝 구간 34cm"),
    ("손 좌표가 추측값", "손이 화면 밖으로 나가거나 가려짐", "손목 신뢰도<0.5: 14–19%"),
    ("몸통·다리 왜곡", "다리를 추측해 뒤로 기울어짐\nPose 33점에는 손가락이 없음", "옆에서 본 다리가 뒤로 기울어짐"),
]
cw, gap, y0 = 2.95, 0.17, 2.6
for i, (t, d, stat) in enumerate(problems):
    x = 0.48 + i * (cw + gap)
    box(s, x, y0, cw, 1.5, TINT)
    badge(s, x + 0.16, y0 + 0.15, str(i + 1), BLUE, size=0.36, fsize=12)
    text(s, x + 0.62, y0 + 0.17, cw - 0.75, 0.35, t, size=14, bold=True)
    text(s, x + 0.18, y0 + 0.6, cw - 0.36, 0.55, d, size=11, color=MUTED, space_after=0)
    text(s, x + 0.18, y0 + 1.14, cw - 0.36, 0.3, stat, size=11, color=BLUE, bold=True)
picture(s, os.path.join(FIG, "fig1_problems.png"), 2.25, 4.25, h=2.72)
code_note(s, "Code: scripts/p1_create_raw_keypoints_local.py  (원본 p1_create_raw_keypoints.py 의 직접 녹화 영상 버전)")

# ---------------------------------------------------------------- 3. post-processing
s = slides[2]
clear_prompts(s)
headline(s, "제공된 높이 보정 + 수어 영상용 후처리 6단계")
box(s, 0.48, 2.0, 3.55, 4.85, TINT)
text(s, 0.72, 2.2, 3.1, 0.35, "제공된 방법", size=16, bold=True, color=BLUE)
text(s, 0.72, 2.6, 3.1, 0.3, "p1_2_post_processing.py", size=11, color=MUTED)
text(s, 0.72, 3.05, 3.1, 2.0,
     ["매 프레임 두 발끝(31·32)의 낮은 y를 바닥으로 보고 몸 전체를 내림",
      "바닥 아래로 내려간 좌표는 0으로 자름",
      [("전신이 보이는 영상을 전제", {"bold": True})]],
     size=13, color=INK, space_after=10)
text(s, 0.72, 5.35, 3.1, 1.3,
     [[("이번 데이터에서는", {"bold": True, "color": ORANGE})],
      "발이 화면 밖이라 바닥 기준 자체가 추측값 → 몸이 위아래로 뜀"],
     size=12, color=INK)
steps = [
    ("0", "2D 보정", "상체 x·y를 화면에 보이는 위치로, 깊이 z만 3D 추정값 사용"),
    ("1", "수어 구간 자르기", "손목이 보이고(신뢰도>0.5) 엉덩이+15cm 위인 구간 ±10프레임"),
    ("2", "팔·손 보간", "신뢰도<0.5 팔·손 관절을 믿을 만한 프레임 사이 선형 보간"),
    ("3", "다리 재구성 + 바닥 1회 고정", "다리를 엉덩이 아래 일직선으로, 바닥 높이는 한 번만 결정"),
    ("4", "스무딩", "Savitzky–Golay 필터 (창 9프레임, 2차)"),
    ("5", "손가락 합치기  (Bonus)", "MediaPipe Hands 21점×2를 손목에 부착 → 관절 75개 CSV"),
]
x0, y0, rh = 4.35, 2.0, 0.62
text(s, x0, y0, 8.4, 0.35, [[("내 후처리   ", {"color": ORANGE}), ("p1_2_post_processing_local.py", {"color": MUTED, "size": 13})]],
     size=16, bold=True)
for i, (n, t, d) in enumerate(steps):
    y = y0 + 0.5 + i * rh
    badge(s, x0, y + 0.02, n, ORANGE, size=0.4, fsize=13)
    text(s, x0 + 0.58, y, 3.0, 0.44, t, size=14, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x0 + 3.55, y + 0.02, 4.9, 0.44, d, size=12, color=MUTED, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
box(s, x0, 6.2, 8.45, 0.65, ORANGE_TINT)
text(s, x0 + 0.22, 6.25, 8.0, 0.55,
     [[("Unity 시각화 (Bonus)  ", {"bold": True, "color": ORANGE}),
       ("75관절 CSV 로더 · 손 회전과 손가락 마디 리타게팅 · 반복/느린 재생 추가", {})]],
     size=12, color=INK, anchor=MSO_ANCHOR.MIDDLE)
code_note(s, REPO + "  ·  scripts/p1_2_post_processing_local.py  ·  unity_scripts/")

# ---------------------------------------------------------------- 4. results (numbers)
s = slides[3]
clear_prompts(s)
headline(s, "몸 흔들림은 거의 사라지고, 손목 떨림은 약 1/3로")
clips = ["Okay", "Sorry", "No"]
hip = {"provided": [3.22, 6.34, 2.54], "improved": [0.06, 0.12, 0.08]}
jit = {"provided": [12.2, 21.3, 16.8], "improved": [4.6, 7.2, 4.2]}


def chart(slide, x, y, w, h, data, title, unit):
    cd = CategoryChartData()
    cd.categories = clips
    cd.add_series("제공된 방법", data["provided"])
    cd.add_series("내 후처리", data["improved"])
    ch = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.has_title = True
    ch.chart_title.text_frame.text = title
    r = ch.chart_title.text_frame.paragraphs[0].runs[0]
    r.font.size, r.font.bold, r.font.name, r.font.color.rgb = Pt(13), True, FONT, INK
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.legend.font.size, ch.legend.font.name, ch.legend.font.color.rgb = Pt(11), FONT, MUTED
    for ser, col in zip(ch.plots[0].series, [GRAY, ORANGE]):
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = col
    pl = ch.plots[0]
    pl.gap_width, pl.overlap = 60, -10
    pl.has_data_labels = True
    dl = pl.data_labels
    dl.font.size, dl.font.name, dl.font.color.rgb = Pt(11), FONT, INK
    dl.number_format, dl.number_format_is_linked = '0.0#', False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    va = ch.value_axis
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0xE3, 0xE7, 0xEC)
    va.format.line.fill.background()
    va.tick_labels.font.size, va.tick_labels.font.color.rgb = Pt(10), MUTED
    va.has_title = True
    va.axis_title.text_frame.text = unit
    vr = va.axis_title.text_frame.paragraphs[0].runs[0]
    vr.font.size, vr.font.color.rgb, vr.font.name = Pt(10), MUTED, FONT
    ca = ch.category_axis
    ca.tick_labels.font.size, ca.tick_labels.font.color.rgb = Pt(12), INK
    ca.format.line.color.rgb = RGBColor(0xC9, 0xD0, 0xD8)


chart(s, 0.48, 1.95, 4.1, 3.2, hip, "엉덩이 높이 흔들림 (수어 구간)", "cm")
chart(s, 4.75, 1.95, 4.1, 3.2, jit, "손목 떨림 (가속도 크기 평균)", "mm / frame²")
for i, (big, small) in enumerate([("−98%", "엉덩이 흔들림, 세 영상 평균"), ("−68%", "손목 떨림, 세 영상 평균")]):
    y = 2.05 + i * 1.55
    text(s, 9.25, y, 3.5, 0.85, big, size=50, bold=True, color=ORANGE, space_after=0)
    text(s, 9.25, y + 0.9, 3.5, 0.35, small, size=13, color=MUTED, space_after=0)
picture(s, os.path.join(FIG, "fig3_skeleton_before_after.png"), 0.48, 5.25, h=1.72)
text(s, 4.45, 5.4, 8.3, 1.5,
     ["같은 프레임(Okay)을 정면·옆에서 비교: 제공된 방법은 다리가 뒤로 기울고 어깨가 비뚤지만, "
      "내 후처리는 곧게 서고 어깨가 수평",
      [("측정  ", {"bold": True, "color": INK}),
       ("엉덩이 흔들림 = 수어 구간 엉덩이 y의 최대−최소,  손목 떨림 = 양 손목 위치 2차 차분 크기의 평균", {})]],
     size=12, color=MUTED, space_after=8)
code_note(s, "Code: scripts/p1_3_compare_local.py → data/figures/summary.csv, *_compare.png")

# ---------------------------------------------------------------- 5. visualization + limits
s = slides[4]
clear_prompts(s)
headline(s, "시각화로 본 결과와 남은 한계")
if UNITY_IMG:
    picture(s, UNITY_IMG, 0.48, 1.95, w=6.3)
    cap = "Unity 재생: 왼쪽 제공된 방법(_target.csv), 오른쪽 내 후처리(_improved.csv)"
else:
    picture(s, os.path.join(FIG, "fig5_okay_filmstrip.png"), 0.48, 1.95, w=6.3)
    cap = ("Okay(괜찮다): 제공된 방법은 손이 카메라 쪽으로 겹쳐 거의 안 보이지만, "
           "내 후처리는 손이 턱 높이까지 올라가고 새끼손가락을 편 모양이 나타남")
text(s, 0.48, 6.0, 6.3, 0.8, cap, size=12, color=MUTED)

text(s, 7.2, 1.95, 5.6, 0.4, "개선된 점", size=16, bold=True, color=ORANGE)
text(s, 7.2, 2.4, 5.6, 1.4,
     ["수어 구간만 남아 재생이 동작 위주로 바뀜",
      "몸이 뜨지 않고 곧게 선 채 팔만 움직임",
      "손가락 데이터로 손 모양이 보임 (예: Okay의 편 새끼손가락)"],
     size=13, color=INK, space_after=6)
text(s, 7.2, 3.85, 5.6, 0.4, "남은 한계", size=16, bold=True, color=BLUE)
limits = [
    ("깊이 방향 동작", "No의 아래팔은 81–97%가 카메라를 향해 정면 영상·정면 시점에서 거의 안 보임"),
    ("손바닥/손등 혼동", "Sorry 가슴 앞 16프레임은 Hands가 손바닥을 반대로 인식 → 손이 뒤집힘"),
    ("데이터 다양성", "사전 영상은 1명·1회 → 파이널은 전신·여러 각도로 직접 촬영 예정"),
]
for i, (t, d) in enumerate(limits):
    y = 4.32 + i * 0.85
    badge(s, 7.2, y + 0.03, "!", BLUE, size=0.34, fsize=12)
    text(s, 7.7, y, 5.1, 0.32, t, size=13, bold=True)
    text(s, 7.7, y + 0.34, 5.1, 0.5, d, size=11, color=MUTED, space_after=0)
code_note(s, "Unity: processed_local/*_target.csv(전) vs *_improved.csv(후) 재생 비교")

prs.save(OUT)
print("saved", OUT)
