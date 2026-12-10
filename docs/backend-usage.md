# 베이스 백엔드 사용법

기존 홈페이지는 그대로 두고 `/editor`에서 기본 편집 폼을 제공한다. 레이아웃·PDF·판짜기는 아직 연결하지 않는다. 현재 단계는 로컬 소유자 편집용이며 인터넷 공개용 관리자 로그인은 없다.

## 실행

프로젝트 디렉터리에서:

```sh
.venv/bin/python -m flask --app app init-db
.venv/bin/python -m flask --app app import-assets
./run.sh
```

`http://127.0.0.1:5050/editor`에서 새 작품을 만들거나 저장된 작품을 선택한다. `slug`는 URL용 식별자로 영문 소문자·숫자·하이픈을 사용한다. 제목과 설명에는 한글을 사용할 수 있다. 블록의 배열 순서가 콘텐츠 순서이며 위/아래 버튼으로 바꾼다. 저장 버튼을 눌러야 반영된다. 다른 탭에서 먼저 저장한 경우 덮어쓰지 않고 충돌을 표시하므로 입력 내용을 복사해 보관하고 최신 내용을 다시 불러온다.

`init-db`는 반복 실행해도 데이터를 삭제하지 않는다. `import-assets`는 상대 경로를 기준으로 파일 정보를 갱신하며 기존 ID와 작품 참조를 보존한다. 삭제된 파일의 DB 기록이나 실제 파일을 자동으로 삭제하지 않는다. 기존 manifest는 수정하지 않는다. Mac에서 클라우드에만 보관된 원본은 내려받는 동안 등록에 시간이 걸릴 수 있다. 파일 형식 확인이 실패하면 오류를 표시하고 해당 실행의 DB 변경은 반영하지 않는다. `.venv`, DB와 세션 키가 있는 `instance/`는 Git에 넣지 않는다. 콘텐츠 백업은 서버를 중지한 상태에서 `instance/`와 `assets/`를 함께 복사한다.

## API

| 요청 | 결과 |
| --- | --- |
| `GET /api/works` | `{ "works": [...] }`, 표시 순서와 ID로 정렬된 작품 정보 |
| `GET /api/works/<id>` | 작품 정보와 `blocks` 배열 |
| `GET /api/assets` | `{ "assets": [...] }`, 에셋 정보와 제공 URL |
| `GET /api/editor/session` | 현재 세션의 `csrf_token` |
| `POST /api/editor/works` | 새 작품 전체 저장, 201 |
| `PUT /api/editor/works/<id>` | 기존 작품과 블록 전체 저장, 200; 읽었던 `version` 필수 |

쓰기 요청은 JSON과 `X-CSRF-Token` 헤더를 사용한다. 브라우저 요청은 같은 출처의 세션 쿠키를 함께 전송한다. 편집 화면이 이 과정을 처리한다. 400은 잘못된 입력, 403은 편집 접근 거부, 404는 없는 작품, 409는 버전/slug 충돌이다. API 오류는 `{ "error": "설명" }` 형태다.

생성 예시:

```json
{
  "slug": "tree",
  "title": "나무",
  "year": "2026",
  "description": "작품 소개",
  "sort_order": 0,
  "blocks": [
    { "kind": "text", "text": "본문" },
    { "kind": "image", "asset_id": 1, "caption": "사진 설명", "alt_text": "대체 텍스트" }
  ]
}
```

`asset_id`는 실제 `/api/assets` 응답에서 선택한다. 수정할 때는 조회 응답의 작품 `version`과 기존 블록 `id`를 유지한다. 새 블록은 `id`를 생략한다. 수정 요청에서 빠진 블록은 작품에서 제거되지만 에셋 원본은 남는다. 작품/에셋 삭제 API는 제공하지 않는다. 모든 문자열은 일반 텍스트이며 HTML로 실행하지 않는다.

## 파일 형식과 접근 범위

등록 명령은 운영체제의 `file` 명령으로 실제 MIME을 확인한다(macOS 기본 제공). 이미지·영상만 등록하며 PDF·폰트·관리 문서·숨김 파일과 심볼릭 링크는 건너뛴다. PNG/GIF/JPEG는 크기를 읽고 나머지 형식의 미확인 크기는 null로 둔다. 확장자와 실제 형식이 다르면 `format_mismatch`에 표시한다. HEIC 등은 브라우저에서 보이지 않을 수 있으며 이 단계에서는 원본 변환을 하지 않는다.

기본 설정은 localhost/127.0.0.1/IPv6 loopback 호스트만 허용한다. `/editor`와 편집 API는 loopback에서 온 요청만 허용하며 교차 출처 요청과 잘못된 CSRF 토큰을 거부한다. 프록시 헤더로 접근 권한을 판단하지 않는다. 원격 배포 전에 별도 관리자 인증을 구현해야 한다. 앱 설정 `LOCAL_EDITING=False`로 편집 경로 전체를 닫을 수 있다.

## 검증

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m pip check
```

테스트는 임시 SQLite·임시 에셋을 사용하며 사용자의 작품 DB를 변경하지 않는다.
