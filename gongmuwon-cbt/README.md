# 2027 9급 지방직 교육행정 CBT (GitHub Pages & Branch 형상관리 프로젝트)

## 1. 프로젝트 디렉터리 구조
```text
gongmuwon-cbt/
├── .github/workflows/deploy-pages.yml   # main push 시 자동 빌드 & GitHub Pages 배포
├── index.html                           # 직렬 선택 포털 (루트 진입 페이지)
├── scripts/build.py                     # 템플릿 + 과목별 JSON -> index.html 자동 빌드
├── init_git_repo.sh / .bat              # 최초 Git 저장소·브랜치·v1.0.0 태그 초기화
└── 9급/
    └── 지방직/
        └── 교육행정/
            ├── index.html               # 빌드된 최종 배포 앱 (400문항)
            ├── src/
            │   └── app_template.html    # UI/UX·기능 수정용 원본 템플릿
            └── data/
                ├── question_bank_400.json
                ├── shared_patch.json
                └── banks/
                    ├── q_korean.json    # 국어 100문항
                    ├── q_english.json   # 영어 100문항
                    ├── q_admlaw.json    # 행정법총론 100문항
                    └── q_edu.json       # 교육학개론 100문항
```

## 2. GitHub Pages 최초 배포 방법 (최초 1회)
1. GitHub에서 새 저장소(예: `gongmuwon-cbt`, Public 권장)를 생성합니다.
2. 이 폴더에서 `init_git_repo.sh`(Mac/Linux) 또는 `init_git_repo.bat`(Windows)를 실행해 `main` 브랜치와 `v1.0.0` 태그, `develop` 브랜치를 생성합니다.
3. GitHub 저장소를 연결하고 push 합니다.
   ```bash
   git remote add origin https://github.com/<본인아이디>/gongmuwon-cbt.git
   git push -u origin main --tags
   git push -u origin develop
   ```
4. GitHub 저장소 → **Settings → Pages → Build and deployment → Source**를 **`GitHub Actions`**로 선택합니다.
5. 약 1분 후 아래 주소로 자동 배포됩니다.
   - 포털: `https://<본인아이디>.github.io/gongmuwon-cbt/`
   - 교육행정 CBT 직행: `https://<본인아이디>.github.io/gongmuwon-cbt/9급/지방직/교육행정/`

## 3. 브랜치 기반 형상관리 규칙 (권장)
- `main`: 실제 GitHub Pages에 서비스되는 안정 버전 (직접 커밋 대신 PR 머지 권장)
- `develop`: 다음 배포를 위해 변경사항을 통합 테스트하는 브랜치
- 기능·콘텐츠 작업 브랜치 (목적별 분기):
  - 문제 추가/수정: `content/edu-2027-batch2`, `content/fix-admlaw-69`
  - UI/UX 개선: `feat/ui-darkmode`, `feat/mobile-omr`
  - 신규 기능: `feat/timer-sound`, `feat/bookmark-export`
  - 버그 수정: `fix/infinite-filter`

## 4. 일상적인 수정 → 빌드 → 배포 흐름
```bash
# 1) develop에서 새 작업 브랜치 생성
git checkout develop
git checkout -b content/add-korean-101-125

# 2) 문항 JSON(data/banks/*.json) 또는 UI(src/app_template.html) 수정 후 로컬 빌드 확인
python3 scripts/build.py

# 3) 커밋 & 푸시 -> GitHub에서 PR 생성 -> main 머지 시 GitHub Pages 자동 배포!
git add .
git commit -m "content(국어): 2027 예상문항 101~125번 추가"
git push -u origin content/add-korean-101-125
```
