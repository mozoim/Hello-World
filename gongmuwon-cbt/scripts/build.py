#!/usr/bin/env python3
"""9급/지방직/교육행정 CBT 자동 빌드 스크립트

src/app_template.html + data/banks/*.json -> index.html 및 data/question_bank_400.json 생성
GitHub Actions 또는 로컬에서 문제/UI 수정 후 실행하세요.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAM_DIR = os.path.join(ROOT, '9급', '지방직', '교육행정')
TPL_PATH = os.path.join(EXAM_DIR, 'src', 'app_template.html')
BANKS_DIR = os.path.join(EXAM_DIR, 'data', 'banks')
MASTER_JSON_PATH = os.path.join(EXAM_DIR, 'data', 'question_bank_400.json')
OUT_HTML_PATH = os.path.join(EXAM_DIR, 'index.html')

BANK_FILES = ['q_korean.json', 'q_english.json', 'q_admlaw.json', 'q_edu.json']

def main():
    all_qs = []
    seen_ids = set()
    for fn in BANK_FILES:
        path = os.path.join(BANKS_DIR, fn)
        if not os.path.exists(path):
            print(f'[ERROR] 파일이 없습니다: {path}', file=sys.stderr)
            sys.exit(1)
        with open(path, 'r', encoding='utf-8') as f:
            items = json.load(f)
        for q in items:
            qid = q.get('id')
            if not qid or qid in seen_ids:
                print(f'[ERROR] 중복되거나 비어있는 문항 ID: {qid} ({fn})', file=sys.stderr)
                sys.exit(1)
            seen_ids.add(qid)
        all_qs.extend(items)
        print(f'  - {fn}: {len(items)}문항 로드 완료')

    with open(MASTER_JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(all_qs, f, ensure_ascii=False, indent=2)

    with open(TPL_PATH, 'r', encoding='utf-8') as f:
        tpl = f.read()

    if '__QUESTION_BANK_JSON__' not in tpl:
        print('[ERROR] app_template.html에 __QUESTION_BANK_JSON__ 플레이스홀더가 없습니다.', file=sys.stderr)
        sys.exit(1)

    qjson = json.dumps(all_qs, ensure_ascii=False).replace('</script>', '<\\/script>')
    out_html = tpl.replace('__QUESTION_BANK_JSON__', qjson, 1)

    with open(OUT_HTML_PATH, 'w', encoding='utf-8') as f:
        f.write(out_html)

    print(f'[OK] 총 {len(all_qs)}문항 빌드 완료 -> {OUT_HTML_PATH}')

if __name__ == '__main__':
    main()
