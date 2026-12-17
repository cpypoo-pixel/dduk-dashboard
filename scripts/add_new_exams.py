# -*- coding: utf-8 -*-
"""엠노트 문제편집기에 새로 등록된 시험지(학교 내신 + 학평/평가원 모의평가/수능)를 찾아
수집 대상 목록(exam_match_result.json)에 추가하고, 새 교재도 확인해 알림 파일(data/new_registrations.txt)을 만든다.
시트는 보지 않고 엠노트 목록만 기준으로 한다. 조회만 하며 엠노트 데이터는 수정하지 않는다.
사용: python scripts/add_new_exams.py          # 미리보기 (파일 변경 없음)
      python scripts/add_new_exams.py --apply  # 대상 목록에 추가 + 알림 파일 작성 (갱신 때 자동 실행)"""
import sys, json, subprocess, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
sys.path.insert(0, str(Path(__file__).parent))
from exam_name_meta import parse_any

MATCH_FILE = DATA_DIR / "exam_match_result.json"
LIVE_FILE = DATA_DIR / "booklist_live.json"
KNOWN_BOOKS_FILE = DATA_DIR / "known_editor_books.json"   # 알림용: 이미 알려준 엠노트 교재 ID들
REPORT_FILE = DATA_DIR / "new_registrations.txt"


def main():
    apply = "--apply" in sys.argv
    subprocess.run([sys.executable, str(Path(__file__).parent / "fetch_live_booklist.py")], check=True)
    live = json.loads(LIVE_FILE.read_text(encoding="utf-8"))["data"]["bookList"]
    match = json.loads(MATCH_FILE.read_text(encoding="utf-8"))
    known = {str(t["book_id"]) for t in match["matched"]}

    new_rows, skipped = [], []
    for b in live:
        if b["book_type"] != "01" or b["book_id"] in known:
            continue
        meta = parse_any(b["book_nm"], b["grade"], b["semester"])
        if meta is None:
            skipped.append(b)  # 입반테스트, EBS 봉투 모의고사 등
            continue
        new_rows.append({
            "sheet": meta["sheet"], "name": b["book_nm"], "excel_item_count": None,
            "book_id": b["book_id"], "is_review_complete": b["is_review_complete"],
            "source": "엠노트 신규", "data_type": meta["data_type"],
        })

    # 교재: 수집 대상은 그대로 두고, 새로 등록된 것만 알려준다 (처음 실행 시에는 현재 목록을 기준선으로 저장)
    live_books = {b["book_id"]: b["book_nm"] for b in live if b["book_type"] == "02"}
    first_run = not KNOWN_BOOKS_FILE.exists()
    prev_books = set(json.loads(KNOWN_BOOKS_FILE.read_text(encoding="utf-8"))) if not first_run else set(live_books)
    new_books = [(i, n) for i, n in live_books.items() if i not in prev_books]

    by_kind = {}
    for r in new_rows:
        by_kind.setdefault(r["sheet"], []).append(r)
    lines = [f"[{time.strftime('%Y-%m-%d %H:%M')}] 엠노트 신규 등록 확인"]
    lines.append(f"시험지 {len(new_rows)}건 추가: " + (", ".join(f"{k} {len(v)}건" for k, v in by_kind.items()) or "없음"))
    for k, v in by_kind.items():
        lines.append(f"  <{k}>")
        lines += [f"    {r['book_id']} {r['name']}" for r in v[:200]]
    lines.append(f"교재 신규 등록 {len(new_books)}권 (대시보드 수집 대상 아님, 알림만)")
    lines += [f"    {i} {n}" for i, n in new_books[:100]]
    lines.append(f"제외한 시험지 {len(skipped)}건 (입반테스트, EBS 봉투 모의고사 등)")
    print("\n".join(lines))

    if not apply:
        print("\n(미리보기만 했습니다. 추가하려면 --apply)")
        return
    if new_rows:
        match["matched"].extend(new_rows)
        added = {r["name"] for r in new_rows}
        match["unmatched"] = [u for u in match["unmatched"] if u["name"] not in added]
        MATCH_FILE.write_text(json.dumps(match, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[저장] exam_match_result.json 대상 시험지 {len(match['matched'])}건")
    KNOWN_BOOKS_FILE.write_text(json.dumps(sorted(live_books), ensure_ascii=False), encoding="utf-8")
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
