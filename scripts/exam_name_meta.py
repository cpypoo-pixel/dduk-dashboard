# -*- coding: utf-8 -*-
"""내신 시험지 이름에서 연도/중간기말/지역을 읽어내고, 학년/학기는 엠노트 목록의 코드를 쓴다.
(시트를 쓰지 않고 엠노트 정보만으로 메타데이터를 만든다.)
이름 형식: "{학년번호}-{학기} {연도} [수학] {시/도} {시/군/구} {학교} {중간|기말}[_또는 공백 뒤 과목]"
예) "10-2 2025 수학 서울특별시 서초구 상문고 기말", "11-1 2026 수학 서울특별시 강남구 현대고 기말 확통"
"""
import re

# 엠노트 book-list의 grade 코드 -> 학년 (기존 대시보드 데이터와 일치함을 확인)
GRADE_BY_CODE = {"21": "중1", "22": "중2", "23": "중3", "31": "고1", "32": "고2", "33": "고3"}
SHEET_BY_LEVEL = {"중": "4. 중등내신(시험지)", "고": "2. 고등내신(시험지)"}

_PAT = re.compile(
    r"^(?P<g>\d{1,2})-(?P<sem>\d)\s+(?P<year>\d{4})\s+(?:수학\s+)?"
    r"(?P<sido>\S+(?:특별시|광역시|특별자치시|특별자치도|도))\s+(?P<gu>\S+)\s+(?P<school>.+?)\s+"
    r"(?P<kind>중간|기말)(?:[_\s]\S+)?$"
)


MOCK_SHEETS = {
    "학력평가": "5. 학력평가",
    "평가원 모의평가": "5. 평가원 모의평가",
    "수능": "5. 수능",
}
_MOCK_YEAR = re.compile(r"^(\d{1,2})-(\d)\s+(\d{4})")


def parse_mock_name(name, grade_code=None, semester_code=None):
    """학평/평가원 모의평가/수능 시험지면 메타데이터 dict, 아니면 None.
    (대치 입반테스트, EBS 봉투 모의고사 등은 해당하지 않음)"""
    name = str(name).strip()
    m = _MOCK_YEAR.match(name)
    grade = GRADE_BY_CODE.get(str(grade_code))
    if not m or not grade:
        return None
    if "전국연합학력평가" in name:
        sheet = MOCK_SHEETS["학력평가"]
    elif "대학수학능력시험" in name and "모의평가" in name:
        sheet = MOCK_SHEETS["평가원 모의평가"]
    elif "대학수학능력시험" in name:
        sheet = MOCK_SHEETS["수능"]
    else:
        return None
    sem = str(int(semester_code)) if semester_code else m.group(2)
    return {"학년": grade, "학기": f"{sem}학기", "연도": m.group(3), "중간기말": "",
            "지역시도": "", "지역구": "", "학교": "", "sheet": sheet}


def parse_any(name, grade_code=None, semester_code=None):
    """학교 내신 또는 학평/모고/수능이면 메타데이터 dict(+ data_type), 아니면 None."""
    meta = parse_exam_name(name, grade_code, semester_code)
    if meta:
        return {**meta, "data_type": "내신"}
    meta = parse_mock_name(name, grade_code, semester_code)
    if meta:
        return {**meta, "data_type": "모의고사"}
    return None


def parse_exam_name(name, grade_code=None, semester_code=None):
    """학교 내신 시험지 이름이면 메타데이터 dict, 아니면 None. 학년이 정해지지 않으면 None."""
    m = _PAT.match(str(name).strip())
    if not m:
        return None
    grade = GRADE_BY_CODE.get(str(grade_code))
    if not grade:
        return None
    sem = str(int(semester_code)) if semester_code else m["sem"]
    return {
        "학년": grade,
        "학기": f"{sem}학기",
        "연도": m["year"],
        "중간기말": m["kind"],
        "지역시도": m["sido"],
        "지역구": m["gu"],
        "학교": m["school"],
        "sheet": SHEET_BY_LEVEL[grade[0]],
    }
