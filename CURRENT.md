**2026-12-10 — GitHub 최초 푸시 완료**

프로젝트 전용 Git 저장소와 origin https://github.com/nujoe/wtp.git 연결. 코드·문서·기존 포트폴리오 에셋을 커밋 대상으로 준비했다. .venv, instance(DB·세션 키), 환경변수, private-backups, output 및 연락처·타 강사 콘텐츠 검토가 필요한 assets/iyohouse-2026-12-10은 제외하며 로컬 원본은 보존한다. 253개 파일 약 524MiB의 초기 커밋 760f3dc를 origin/main으로 푸시했다. 로컬 브랜치는 codex/initial-backend이며 origin/main을 추적한다. 백엔드 테스트 12개 통과. 이후 푸시는 `git push origin HEAD:main`을 사용한다. 초기 자료의 공백/CRLF 경고는 원본 보존을 위해 수정하지 않았다. HTML/CSS 및 앱 동작 변경 없음.

**현재 상태 — 2026-11-25**

베이스 백엔드 구현됨: 승인된 설계를 바탕으로 Flask 앱 팩토리, SQLite 작품·에셋·콘텐츠 블록 저장, 조회/생성/전체 수정 API, init-db/import-assets 명령을 구현했다. 반복 초기화·에셋 등록은 기존 데이터를 보존한다. 작품/블록 저장은 단일 트랜잭션이며 version 충돌은 409로 거부한다. 추가 런타임 패키지는 설치하지 않았다.

기본 인터페이스 구현됨: 사용자의 후속 요청에 따라 `/editor`에 Jinja와 브라우저 기본 폼 요소로 작품 입력·에셋 선택·블록 추가/제거/순서 변경·저장 기능을 제공한다. `templates/editor.html`, `templates/_block_fields.html`, `static/js/editor.js`, `static/css/editor.css`를 추가했다. 새 CSS는 기존 GulimChe 폰트 연결만 담당한다. 기존 `templates/index.html`, `static/css/style.css`, `static/js/main.js`는 작업 전후 SHA-256 일치로 보존을 확인했다.

실제 데이터: `instance/archive.sqlite3`를 초기화하고 이미지·영상 169개를 등록했다. PDF·폰트·manifest·README·숨김 파일 14개는 제외했다. 작품 데이터는 아직 0개이며 브라우저 검증용 작품은 별도 임시 DB에서만 작성했다. 원본과 manifest는 수정하지 않았다. `tree/treesketch.png`의 실제 형식은 image/heic로 표시한다. PNG/GIF/JPEG의 크기를 읽고 기타 미확인 크기는 null이다.

검증됨: `.venv/bin/python -m unittest discover -s tests -v` 12개 통과. 저장 후 앱 재생성·재조회, 블록 순서/ID, stale 버전 충돌, 잘못된 에셋/타 작품 블록 참조, 잘못된 입력, 중복 slug, 초기화/등록 반복, 파일 경로/심볼릭 링크, 로컬 접근·출처·CSRF 검사, Jinja escape 및 아이콘 MIME 별칭을 검증했다. pip check에서 의존성 충돌 없음. 브라우저 임시 DB에서 생성·저장·이미지 선택·순서 변경·재조회 및 설명/본문/캡션 첫 줄바꿈 보존을 확인했다. 저장 중 모든 입력 잠금도 지연 요청으로 검증했다. 실제 `/editor`에서 등록 에셋 169개와 기본 폼을 확인했다. 메인·편집 화면 및 API의 HTTP 200, SQLite integrity_check=ok, 실제 에셋 재등록 후 169개 유지도 확인했다. 파일 읽기 지연으로 재등록 1회가 중단되었으나 DB 부분 변경 없이 보존되었고, 형식 확인 대기 한도를 120초로 늘린 뒤 재등록이 완료되었다. 실제 형식 불일치 표시에는 알려진 HEIC 파일 1개만 남는다.

접근/실행: `./run.sh`로 localhost:5050 개발 서버 실행. 편집 주소는 `http://127.0.0.1:5050/editor`. 편집은 loopback 접속과 동일 출처·세션 CSRF로 제한하며 원격 관리자 로그인은 아직 없다. `LOCAL_EDITING=False`로 편집 경로를 닫을 수 있다. 실행·API·백업 설명은 `docs/backend-usage.md`에 있다.

미구현/다음 단계: 사용자의 메인 레이아웃에 콘텐츠를 배치하는 작업, 같은 레이아웃의 최종 CMS, 출력용 책 구성, 판형 반응 규칙, PDF·프렌치폴드/새들스티치 판짜기, 업로드 및 원격 인증은 후속 범위다. 프로젝트 전용 Git 초기화나 GitHub push는 하지 않았다. 지정 저장소는 `https://github.com/nujoe/wtp`다.

**이전 작업 기록 (아래의 미구현 설명은 각 기록 당시 상태)**

최신 설계 기록 — 2026-11-25: 사용자 요청으로 베이스 백엔드 설계만 `docs/backend-design.md`에 정리했다. Flask 앱 하나 + SQLite의 작품·에셋·콘텐츠 블록 구조를 제안하고, 책 구성·PDF·판짜기는 후속 단계로 구분했다. 이는 제안이며 코드나 DB를 구현하지 않았다. 사용자가 지정한 `https://github.com/nujoe/wtp`는 확인 당시 빈 저장소였으며 향후 프로젝트 관리 대상으로 기록했다. Git 초기화·remote 연결·커밋·push는 하지 않았다. 현재 `templates/index.html`에는 사용자가 작성한 헤더와 print/pdf/pages/spread 버튼 등이 있으므로 아래의 빈 화면 설명은 최초 세팅 당시 기록이다. 사용자 HTML·CSS는 변경하지 않았다. 검증은 로컬 파일 및 GitHub 저장소 상태의 읽기 확인에 한정되며, 편집 권한 범위·판형 대응 규칙·출력 도구는 미정이다.

확정: Flask + Jinja + 바닐라 JavaScript + SQLite 방향. 프로젝트 폰트는 굴림체. 사용자가 레이아웃과 HTML·CSS를 직접 편집하고, 에이전트가 실행 환경과 기능 연결을 담당한다.

구현됨: 프로젝트 안에 `.venv`를 만들고, 홈페이지와 CSS·JS·에셋을 불러올 최소 Flask 구조를 준비했다. 눈에 보이는 레이아웃은 비워뒀다. SQLite는 Python 기본 모듈을 사용하며 아직 테이블과 저장 기능을 만들지 않았다. Paged.js와 판짜기 기능도 이후 검증 대상이다.

직접 편집할 파일:

- `templates/index.html`: HTML 레이아웃.
- `static/css/style.css`: 굴림체 우선 설정과 사용자 스타일.
- `static/js/main.js`: 이후 동작 연결.
- `app.py`: Flask와 에셋 경로.

에셋 143개는 정리되어 있으며 목록은 `assets/manifest.json`에 있다. `assets/tree/treesketch.png`는 실제 형식이 HEIF인 원본 파일이다.

폰트 구현됨: 사용자가 제공한 `https://github.com/googlefonts/gulim`의 커밋 `012723a8d5b6a6dc920330f26d165422c3014fd6`에서 hinted GulimChe Regular와 OFL·저자 정보를 받아 `static/fonts/gulim/`에 보관했다. WOFF2로 압축하고 CSS의 `WTP GulimChe` 별칭으로 연결했다. 원본 TTF는 4,711,304바이트, WOFF2는 1,894,316바이트다. 원본 글리프를 서브셋하지 않았다. 이후 사용자 요청으로 현재 Mac 계정에도 설치했다(아래 기록).

폰트 검증됨: 저장소 Git blob 해시가 일치한다. WOFF2 변환 전후 name·cmap·hmtx·post 테이블이 일치하며, 실제 서버의 WOFF2 HTTP 200과 MIME, 응답 바이트, 라이선스 파일 응답을 확인했다. 현재 본문은 비어 있어 실제 문장 조판 및 PDF의 폰트 임베딩은 아직 검증하지 않았다. 폰트 도구는 uvx의 독립 환경을 사용했으며 Flask 가상환경과 requirements.txt는 바꾸지 않았다.

영문 폰트 후보: 사용자가 Menlo도 고려한다고 말했다. 현재 Mac의 `/System/Library/Fonts/Menlo.ttc`를 확인했다. Menlo는 프로젝트에 복사하거나 기본 CSS에 적용하지 않았다. 현재 한글·영문은 모두 GulimChe를 사용하도록 설정했다.

검증됨: Python 3.14.7, Flask 3.1.3, Jinja 3.1.6. `pip check` 통과. 실제 로컬 서버에서 홈페이지·CSS·JS의 HTTP 200, Jinja 렌더링, 기존 PNG 에셋의 부분 요청, 없는 파일과 에셋 폴더 밖 경로의 404를 확인했다. SQLite 메모리 DB의 한글 저장·조회도 확인했다. 의존성 버전은 `requirements.txt`에 기록했다.

로컬 서버는 `./run.sh`로 시작했으며 당시 주소는 `http://127.0.0.1:5050`이었다. 새 작업에서 실행 상태를 다시 확인한다. CMS, 콘텐츠 데이터 저장, 판형 변경, PDF 출력은 미구현이고 해당 기능을 검증한 것은 아니다.

다음 작업: 사용자가 HTML·CSS로 레이아웃을 구성한다. 편집할 요소와 뷰 전환 동작이 구체화되면 저장 데이터와 JavaScript를 연결한다.

프로젝트 전용 Git 저장소는 아직 만들지 않았다. 자세한 실행 방법과 의도는 `README.md`, 출처는 `docs/web-to-print-research.md`에 있다.

2026-11-16 han 자료 추가: `assets/han/`에 플러그인 최종/대안 영상, 진 소개 콘텐츠, 펼침면 PNG 9장 등 총 31개를 복사했다. 모든 복사본의 SHA-256이 원본과 일치한다. 목록은 `assets/han/manifest.json`, 안내는 같은 폴더의 README에 있다. 기존 143개 에셋 목록과 별도로 관리하며 사이트 화면 배치는 아직 하지 않았다.

2026-11-16 영상 추가: `assets/han/zine/hangul_zine_landscape_0.4s_1920x1080.mp4` — 가로 1920×1080, 9장면×0.4초=3.6초. 108프레임 및 복사본 SHA-256 일치 확인. 기존 0.7초 영상 보존. han 에셋 총 32개.

2026-11-16 플러그인 영상 배속본 추가: `assets/han/plugin/han_feed_clean_1.5x_1080x1350.mp4`. 상단 탭·하단 바 제거한 전체 화면 영상을 1.5배속으로 변환, 1080×1350·약 29.2초. ffprobe 확인 및 복사본 SHA-256 일치. 원본 유지, han 에셋 총 33개.

2026-11-16 가로 진 영상 0.2초 버전 추가: `assets/han/zine/hangul_zine_landscape_0.2s_1920x1080.mp4`. 9장면×0.2초=1.8초, 1920×1080, 54프레임 확인. 복사본 해시 일치, 기존 버전 보존.

2026-11-21 Mac 폰트 설치: 사용자 요청에 따라 프로젝트의 원본 `gulimche-Regular.ttf`를 `/Users/eojun/Library/Fonts/gulimche-Regular.ttf`에 설치했다. 원본과 설치본 SHA-256 일치 및 macOS CoreText의 사용 가능한 폰트 목록에서 `GulimChe` 인식을 확인했다. 현재 사용자 계정용 설치이며 웹사이트 CSS는 변경하지 않았다. 인디자인 내 선택·조판은 직접 검증하지 않았다.

2026-12-09 인디자인 배치 요청: 열린 Adobe InDesign 2026의 미저장 `Untitled-1` 문서(A4 세로, 3페이지)를 화면으로 확인했다. 1페이지 표지, 2페이지 이름만 있는 빈 본문, 3페이지 제목·설명용 더미텍스트·웹사이트 이미지 구성이다. 사용자는 더미텍스트 영역에 추후 설명을 넣을 예정이며 배치만 요청했다. assets/의 프로젝트별 파일 목록을 확인했다. UI에서 임시 4페이지 추가·프레임 복제를 시도했으나 파일 선택창 경로 입력이 작동하지 않고 Computer Use 오류(elementPresumedOOPAndNotFound)가 발생했다. 임시 붙여넣기와 페이지 추가를 실행 취소하여 3페이지 상태로 복원한 것을 확인했다. 에셋 배치와 저장은 미완료. 원본 에셋 및 웹사이트 코드는 수정하지 않았다. 후속으로 인디자인 스크립트 방식 사용 가능 여부를 사용자에게 문의한다.

2026-12-09 인디자인 스크립트 배치 완료: 사용자의 명시적 스크립트 사용 승인 후 열린 문서의 3페이지를 기준으로 10페이지를 추가했다(총 13페이지). tree, pixels, object, mushrooms, dinav, dataspace, dyson, coding, chair, han 폴더에서 대표 정지 이미지 31개를 배치했다. 기존 1–3페이지는 유지했고, 추가 페이지의 제목·이름·설명용 더미텍스트와 텍스트 프레임 좌표를 원본 그대로 유지했다. 하단 이미지 영역만 1/2/3/4개 모듈로 나누고 원본 텍스트 열의 1파이카 간격을 사용했다. 이미지 비율을 유지하여 프레임 안에 맞췄다. 영상과 모든 변형 에셋을 전부 삽입한 것은 아니다. chair는 기존 임시 분류 이름을 그대로 사용한 배치다.
저장: output/indesign/portfolio-layout.indd. 작업 전 사본: output/indesign/portfolio-before-layout.indd. 재현 스크립트: output/indesign/place-assets.jsx. 각 페이지 JPEG 미리보기와 placement-report.txt, verification.txt를 같은 폴더에 기록했다. 추가 10페이지 JPEG를 직접 확인했다. 원본 에셋, HTML/CSS/JS, 폰트 설정은 수정하지 않았다. 더미 제목 역시 그대로 남아 있으며 설명/제목 내용 교체는 사용자 후속 편집 사항이다.
최종 검증: 총 13페이지, 추가 페이지 텍스트 내용·위치 일치(좌표 부동소수점 오차 허용), 텍스트 넘침 없음, 추가 이미지 링크 정상. verification.txt의 Issues: 0 확인. 인디자인 화면은 첫 추가 페이지(4페이지)로 이동했다.


**2026-12-09 — AKL 원본 웹사이트 포트폴리오 에셋 추가**

구현됨: `assets/akl/original-website-2026-12-09/`에 4K PNG 13장, 부분 촬영 2장, 초기 구상 이미지 2장, 이미지 목록 HTML·전체 미리보기, 소개문·캡션 CSV, 원본 API/README/샘플 데이터/발표 PDF를 정리했다. 본문 촬영은 원본 `art-hackathon/dist` 빌드를 사용했다. 검색은 기존 샘플 응답, 문서 프리뷰·분해는 프로젝트 README와 촬영용 유사도 값으로 재현했다. 유료 API나 실제 임베딩 결과를 검증한 자료는 아니며 각 파일의 출처를 README와 manifest에 기록했다.

검증됨: 13장 모두 3840×2160 PNG이며 이미지 디코딩 및 접촉시트 육안 확인 완료. 촬영 브라우저의 pageerror 0건. 그대로 복사한 참고 원본 9개 및 설치한 34개 파일의 SHA-256 일치를 확인했다. 이미지 목록의 로컬 링크가 모두 존재한다. 기존 메인 HTML/CSS/JS 해시는 작업 전후 동일하다.

미진행: WTP 화면 배치·DB 에셋 등록·인쇄 조판·Git 커밋/푸시는 하지 않았다. 사용자가 필요한 이미지를 골라 배치할 수 있는 자료 폴더만 추가했다. 개인 역할과 팀 크레딧 표기는 소개문 내 확인용 초안으로 남겼다.

2026-12-09 인디자인 사용자 3–4페이지 기준 재배치: 사용자가 수정한 현재 문서(10페이지)를 다시 읽었다. 3페이지는 제목·가로선·상단 설명·우측 번호 목록·하단 대표 이미지, 4페이지는 ➋–➎ 번호와 좌우로 엇갈려 겹치는 큰 이미지 구성이다. 이 3–4페이지의 객체 ID·좌표·내용·링크를 작업 전후 비교하여 그대로 보존했다. 기존 1–2페이지도 수정하지 않았다. 사용자가 남긴 tree/object/mushrooms/dinav/han/dyson 순서만 유지하고 이전 에이전트의 5–10페이지를 작업별 소개/상세 2페이지로 대체했다. 사용자 삭제 작업은 복원하지 않았다. 총 16페이지, 새 이미지 28개. 제목은 작업명으로 구분하고 설명 더미텍스트는 기준 3페이지 내용 그대로 유지했다. dyson은 3장으로 구성하며 번호도 ➌까지만 사용했다.
저장: output/indesign/portfolio-layout-v2.indd (현재 열림). 작업 전 사용자 변경 포함 사본: output/indesign/portfolio-before-user-reference-reflow.indd. 재현: output/indesign/reflow-from-user-pages.jsx. user-reference*.jpg와 reflow-preview*.jpg 보관. 대표 소개 페이지 및 모든 상세 페이지 미리보기 육안 확인. 스크립트 검증: 더미텍스트 일치, 추가 이미지 링크 정상, 텍스트 넘침 없음(Issues 0). 기존 에셋·웹사이트 코드 변경 없음. 원본 스크린샷 링크 하나는 사용자 기준 페이지에 있던 Downloads 경로를 그대로 유지했다.


2026-12-10 이요하우스 자료 보관: assets/iyohouse-2026-12-10에 공개 CMS 콘텐츠와 미디어, 준 @djwns1234 워크숍 자료를 분리 보관했다. 코드 최신 클론·Git 이력 번들·기존 로컬 작업본·CMS 원본·워크숍 메타데이터는 private-backups/iyohouse-2026-12-10에 저장했다. 신청자·회원·결제 데이터 및 환경 비밀키는 제외했다. 레거시 iyohouse-total 원격은 접근 불가. 미디어 SHA-256과 Git bundle verify 검증. 상세 건수·오류는 백업 manifest.json 참조. 기존 HTML/CSS/JS 및 WTP DB 등록은 변경하지 않았다.

2026-12-10 촬영 자료 갱신: assets/iyohouse-2026-12-10/event-portfolio의 PNG 12장과 MP4 2개를 guest / guest@example.com 예시로 재촬영하여 교체했다. website-portfolio에 iyohouse.com 공개 페이지 스크린샷 16장과 이용 흐름 MP4를 추가했다. 1920x1080, 실제 가입·결제·문의 전송 없음. 인증 후 화면은 포함하지 않음. 복사 해시 일치 및 대표 화면 육안 검증. 웹사이트 원본·디자인 수정 없음.
