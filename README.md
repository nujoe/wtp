**WTP — 개인 포트폴리오 아카이브와 웹투프린트**

2026-11-25 현재는 에셋 정리와 자료조사, 로컬 실행 환경 및 베이스 백엔드를 준비했습니다. 작품·콘텐츠 저장과 기본 편집 폼은 사용할 수 있고, 메인 레이아웃 연결과 PDF 생성기는 후속 작업입니다. 최신 검증 상태는 [CURRENT.md](CURRENT.md)에 기록합니다.

[기본 편집 화면](http://127.0.0.1:5050/editor)에서 작품을 만들고 이미지·영상·텍스트를 구성할 수 있습니다. 기존 메인 HTML·CSS는 보존했습니다. 실행·API·DB 백업 방법은 [백엔드 사용법](docs/backend-usage.md)을 참고하세요.

사용자가 사이트의 인터페이스와 전반적인 디자인, HTML·CSS의 직접 편집을 담당합니다. 에이전트는 실행 환경과 기능 연결을 담당합니다. 채택 방향은 Flask, Jinja, 바닐라 JavaScript, SQLite이며 폰트는 굴림체입니다. 사이트와 같은 레이아웃에서 콘텐츠를 편집하고, 대지 크기를 바꾸면 콘텐츠가 대응하며, 일반 PDF·인쇄·제본 방식별 PDF를 제공하는 것이 목표입니다.

실제 사이트 화면은 인디자인과 비슷한 작업 공간으로 디자인하며, 별도 인터페이스로 뷰를 전환할 예정입니다. 뷰의 종류와 구체적인 화면 구성은 사용자가 설계합니다. 인디자인의 모든 편집 기능을 복제한다는 요구는 아닙니다.

기존 큐브 포트폴리오는 이번 사이트에 넣을 **포트폴리오 콘텐츠의 에셋 원본**입니다. 기존 사이트의 디자인, 큐브 인터랙션, 개별 작품의 개념을 새 사이트의 디자인 방향으로 이전한다는 뜻이 아닙니다.

- [자료조사와 프로젝트 이해](docs/web-to-print-research.md)
- [에셋 분류 기준](assets/README.md)
- [원본 → 복사본 목록과 이미지 크기](assets/manifest.json)
- [복사하지 않은 파일과 사유](docs/assets-not-copied.csv)

프렌치폴드는 사용자 확인에 따라 **책의 바깥쪽 가장자리(fore-edge)가 접힌 채 남는 방식**을 뜻합니다. 직각으로 두 번 접는 4분할 접지와 구분합니다.

**실행**

터미널에서 다음을 실행합니다. 가상환경을 따로 활성화하지 않아도 `run.sh`가 프로젝트의 Python을 사용합니다.

```sh
cd /Users/eojun/Desktop/WTP_jinja_FLASK_JS_archive
./run.sh
```

[로컬 미리보기](http://127.0.0.1:5050)를 열고, HTML·CSS를 저장한 뒤 브라우저를 새로고침합니다. 메인 화면은 직접 작성한 HTML을 그대로 사용하고, 저장 기능은 별도 `/editor`에서 확인합니다. 종료는 실행한 터미널에서 `Ctrl+C`입니다. 이 실행기는 로컬 개발용입니다.

**직접 편집할 곳**

| 파일 | 역할 |
| --- | --- |
| [templates/index.html](templates/index.html) | 화면의 HTML. `main#workspace` 내부부터 작성 |
| [static/css/style.css](static/css/style.css) | 굴림체 설정과 CSS |
| [static/js/main.js](static/js/main.js) | 이후 뷰 전환·편집 동작 연결 |
| [app.py](app.py) | Flask 서버와 파일 경로 연결 |

HTML에서 기존 에셋을 쓰는 예시입니다. 사이트 레이아웃에는 아직 배치하지 않았습니다.

```html
<img src="{{ url_for('asset', filename='tree/treefront1.png') }}" alt="나무 프로젝트">
```

Jinja가 처리하는 HTML이므로 파일을 직접 더블클릭하는 대신 로컬 미리보기 주소로 엽니다. CSS에서는 이미지 경로를 `/assets/tree/treefront1.png`처럼 쓸 수 있습니다.

폰트는 사용자가 제공한 [googlefonts/gulim](https://github.com/googlefonts/gulim)의 **GulimChe Regular**를 웹폰트로 포함했습니다. CSS에서는 `WTP GulimChe`라는 이름으로 사용하며, 설치된 시스템 글꼴에 의존하지 않습니다. 파일·라이선스·출처는 [static/fonts/gulim](static/fonts/gulim/README.md)에 있습니다.

영문 **Menlo**는 검토 후보입니다. 현재 기본값은 한글·영문 모두 GulimChe이며, Menlo 파일을 웹에 배포하거나 기본값으로 적용하지 않았습니다. 현재 Mac에는 Menlo가 설치되어 있으므로 다음처럼 폰트 변수만 바꾸면 로컬에서 비교할 수 있습니다.

```css
--font-project: "Menlo", "WTP GulimChe", sans-serif;
```

이 설정은 Menlo가 지원하는 영문·숫자 등에 Menlo를 사용하고, 한글은 GulimChe로 표시합니다. Menlo가 설치되지 않은 기기에서는 GulimChe로 표시됩니다. CSS 선언만으로 Menlo 파일이 다른 기기에 제공되는 것은 아닙니다.

환경을 다시 만드는 경우:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

SQLite는 Python에 포함되어 있어 별도 설치가 필요하지 않습니다. 데이터는 `instance/archive.sqlite3`에 저장됩니다. 새 환경에서는 `.venv/bin/python -m flask --app app init-db`와 `.venv/bin/python -m flask --app app import-assets`를 차례로 실행합니다. Paged.js는 출력 검증 단계에서 연결할 후보입니다.

다른 포트로 실행하려면 `WTP_PORT=5051 ./run.sh`를 사용합니다. 환경 설정은 [Flask 공식 설치 안내](https://flask.palletsprojects.com/en/stable/installation/)를 따랐습니다.
