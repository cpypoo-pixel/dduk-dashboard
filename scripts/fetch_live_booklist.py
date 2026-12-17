# -*- coding: utf-8 -*-
"""엠노트 문제편집기의 현재 교재/시험지 목록(book-list API)을 조회해 data/booklist_live.json에 저장한다.
조회(POST 조회 API)만 수행하며 어떤 데이터도 수정하지 않는다. 이미 열려 있는 book-item-edit 탭의 세션을 재사용한다."""
import sys, json
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
from playwright.sync_api import sync_playwright

OUT = Path(__file__).parent.parent / "data" / "booklist_live.json"

JS = """
async () => {
  const res = await fetch('/api/in/mnote-bank/book-item-edit/book-list', {
    method: 'POST',
    headers: { 'X-Requested-With': 'XMLHttpRequest', 'Content-Type': 'application/json' },
    body: JSON.stringify({ subject: '01' }),
  });
  return await res.json();
}
"""


def main():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://localhost:9333")
        tabs = [pg for pg in browser.contexts[0].pages if "book-item-edit" in pg.url]
        if not tabs:
            print("[오류] book-item-edit 탭이 없습니다. open_editor_tab.py를 먼저 실행하세요.")
            sys.exit(1)
        r = tabs[-1].evaluate(JS)
    books = r["data"]["bookList"]
    OUT.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
    exams = sum(1 for b in books if b["book_type"] == "01")
    print(f"[목록] 전체 {len(books)}건 (시험지 {exams} / 교재 {len(books) - exams}) -> {OUT.name}")


if __name__ == "__main__":
    main()
