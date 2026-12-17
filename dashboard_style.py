# -*- coding: utf-8 -*-
"""대시보드 공통 스타일(애니메이션/카드 효과)을 모든 페이지에서 재사용."""
import streamlit as st

CUSTOM_CSS = """
<style>
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(14px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes popIn {
  0% { opacity: 0; transform: scale(0.92); }
  70% { opacity: 1; transform: scale(1.02); }
  100% { opacity: 1; transform: scale(1); }
}
.block-container { animation: fadeInUp 0.5s ease-out; }
div[data-testid="stMetric"] {
  background: linear-gradient(135deg, rgba(99,102,241,0.07), rgba(99,102,241,0.02));
  border: 1px solid rgba(99,102,241,0.16);
  border-radius: 14px;
  padding: 14px 16px 10px 16px;
  animation: popIn 0.45s ease-out;
  transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
}
div[data-testid="stMetric"]:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(99,102,241,0.18);
  border-color: rgba(99,102,241,0.45);
}
[data-testid="stDataFrame"] {
  animation: fadeInUp 0.6s ease-out;
  border-radius: 10px;
  overflow: hidden;
}
[data-testid="stTabs"] button {
  transition: color 0.15s ease, transform 0.15s ease;
}
[data-testid="stTabs"] button:hover { transform: translateY(-1px); }
div[data-testid="stSelectbox"], div[data-testid="stTextInput"] {
  transition: transform 0.15s ease;
}
hr { opacity: 0.35; }
</style>
"""


def inject():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ---------- 차트 공통 팔레트/스타일 ----------
# 인디고 한 가지 색을 중심으로 쓰고, 상태 색(완료/주의/위험)만 따로 둔다.
PRIMARY = "#6366f1"
PRIMARY_SOFT = "#c7d2fe"
TRACK = "#eef0f6"          # 게이지/도넛의 빈 부분
INK = "#374151"            # 차트 글자색
GRID = "rgba(100,116,139,0.15)"
# 학교급처럼 범주가 있을 때 쓰는 차분한 팔레트 (인디고 계열 + 보조색 2개)
CATEGORY_COLORS = ["#6366f1", "#8b5cf6", "#38bdf8", "#a5b4fc", "#94a3b8"]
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
