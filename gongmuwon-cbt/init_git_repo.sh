#!/usr/bin/env bash
set -e
git init -b main
git config core.quotepath false
git add .
git commit -m "chore: 9급/지방직/교육행정 CBT 초기 버전(v1.0.0 · 400문항)"
git tag -a v1.0.0 -m "초기 400문항 마스터 뱅크 및 문제은행 관리 v1.0.0"
git checkout -b develop
echo ""
echo "[완료] main(v1.0.0) 및 develop 브랜치가 생성되었습니다!"
echo "다음 명령으로 GitHub 원격 저장소에 연결해 push 하세요:"
echo "  git remote add origin https://github.com/<본인아이디>/<저장소명>.git"
echo "  git push -u origin main --tags"
echo "  git push -u origin develop"
