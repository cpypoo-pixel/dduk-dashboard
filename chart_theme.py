"""차트 공통 팔레트와 스타일. (dashboard_style.py에서 분리)"""

# ---------- 차트 공통 팔레트/스타일 ----------
# 인디고 한 가지 색을 중심으로 쓰고, 상태 색(완료/주의/위험)만 따로 둔다.
PRIMARY = "#6366f1"
PRIMARY_SOFT = "#c7d2fe"
TRACK = "#eef0f6"          # 게이지/도넛의 빈 부분
INK = "#374151"            # 차트 글자색
GRID = "rgba(100,116,139,0.15)"
# 학교급처럼 범주가 있을 때 쓰는 차분한 팔레트 (인디고 계열 + 보조색 2개)
CATEGORY_COLORS = ["#6366f1", "#8b5cf6", "#38bdf8", "#a5b4fc", "#94a3b8"]
# 학교급: 초등 → 중등 → 고등으로 갈수록 진해지는 색, 미확인은 회색
LEVEL_COLORS = {"초등": "#c7d2fe", "중등": "#818cf8", "고등": "#4338ca", "미확인": "#cbd5e1"}
SEQUENTIAL = [[0, "#e0e7ff"], [1, "#4f46e5"]]

# Plotly 기본 폰트가 일부 한글 글리프를 지원하지 않아 글자가 깨져 보이는 문제 방지
PLOTLY_FONT = "Pretendard, Malgun Gothic, Apple SD Gothic Neo, Noto Sans KR, sans-serif"


def apply_korean_font(fig):
    """한글 폰트 + 모든 차트에 공통으로 적용되는 깔끔한 기본 스타일."""
    fig.update_layout(
        font=dict(family=PLOTLY_FONT, color=INK, size=13),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        title=dict(font=dict(size=15, color=INK), x=0, xanchor="left"),
        hoverlabel=dict(font_family=PLOTLY_FONT),
    )
    # 축이 있는 차트(막대/영역)에만 해당: 세로 눈금선만 연하게, 축선은 제거
    fig.update_xaxes(showgrid=False, linecolor=GRID, ticks="", automargin=True)
    fig.update_yaxes(gridcolor=GRID, zeroline=False, showline=False, ticks="", automargin=True)
    return fig
