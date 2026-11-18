"""교재 마크다운(.md)들을 HTML 한 페이지(study.html)로 묶는 스크립트.
실행: pip install markdown && python build_html.py
"""
import html
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).parent

SECTIONS = [  # (id, 메뉴 이름, 파일)
    ("plan", "일정표", "README.md"),
    ("sql1", "SQL ① 기본 조회", "sql/01_select.md"),
    ("sql2", "SQL ② 집계·GROUP BY", "sql/02_groupby.md"),
    ("sql3", "SQL ③ NULL·문자열", "sql/03_null_string.md"),
    ("sql4", "SQL ④ JOIN", "sql/04_join.md"),
    ("py1", "파이썬 ① 기초", "python/01_basics.md"),
    ("py2", "파이썬 ② 로그 처리", "python/02_log.md"),
    ("cheat", "치트시트", "cheatsheet.md"),
]
LINKS = {f: (sid, name) for sid, name, f in SECTIONS}


def render(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    text = text.replace("<details>", '<details markdown="1">')
    # 교재끼리의 링크(.md)를 페이지 안 이동(#id)으로 바꾸기
    def fix(m):
        target = m.group(2)
        for f, (sid, name) in LINKS.items():
            if target.endswith(pathlib.Path(f).name):
                label = name if m.group(1).endswith(".md") else m.group(1)
                return f"[{label}](#{sid})"
        return m.group(0)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+\.md)\)", fix, text)
    return markdown.markdown(text, extensions=["fenced_code", "tables", "md_in_html"])


TEMPLATE = (ROOT / "study_template.html").read_text(encoding="utf-8")

nav = "\n".join(
    f'<a href="#{sid}" data-id="{sid}">{html.escape(name)}</a>' for sid, name, _ in SECTIONS
)
body = "\n".join(
    f'<section id="{sid}" class="lesson">{render(f)}</section>' for sid, _, f in SECTIONS
)
out = TEMPLATE.replace("{{NAV}}", nav).replace("{{BODY}}", body)
(ROOT / "study.html").write_text(out, encoding="utf-8")
print("study.html 생성 완료")
