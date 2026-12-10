**포트폴리오 에셋 정리**

원본: `/Users/eojun/Desktop/큐브 포트폴리오`

2026-11-16 정리 결과: 143개 에셋, 약 421.47 MiB. 최상위 10개 분류 폴더에 정리했으며 143개 모두 원본과 복사본의 SHA-256이 일치합니다. 복사 제외 목록은 시스템 파일을 포함해 43개입니다.

파일명과 확장자, 파일 내용은 원본대로 보존하고 폴더만 작업별로 정리합니다. 이미지 압축, 포맷 변환, 원본 삭제, 기존 HTML/CSS/JS 수정은 하지 않습니다. PNG와 WebP 등 서로 다른 버전도 그대로 보존합니다.

| 경로 | 내용 |
| --- | --- |
| `tree/` | tree·10tree 계열, tree 페이지가 참조하는 blueprint·foldingscreen |
| `pixels/` | pixels 계열 |
| `object/` | absence·coffee·optical 계열, 관련 포스터 PDF |
| `object/book/` | 기존 absencebook 폴더 |
| `object/pages/` | 기존 absence reveal pages 폴더 |
| `mushrooms/` | mush 계열, 페이지에서 확인한 m1–m3, 이름이 붙은 영상 |
| `dinav/` | 기존 dinav 폴더 |
| `dataspace/` | 기존 dataspace 폴더 중 범용 스크린샷 이름 제외 |
| `dyson/` | 기존 dyson 폴더 |
| `coding/` | 기존 coding 폴더, codes.html에서 확인한 c1–c3 영상 |
| `chair/` | chair1.png의 파일명 기준 임시 묶음; 독립 프로젝트 확정 아님 |
| `shared/fonts/` | 기존 폰트 자료 |
| `shared/icons/` | 기존 화살표와 파비콘 |
| `shared/cube-textures/` | 기존 큐브에 쓰인 색상 이미지 |

`shared` 자료의 복사는 새 사이트의 폰트·아이콘·디자인 채택을 뜻하지 않습니다. 소속 분류는 에셋을 찾기 위한 것이며 CMS의 최종 프로젝트 분류나 콘텐츠 순서를 정하지 않습니다.

“네이밍된 자료”는 작업을 식별할 수 있는 파일명 또는 이름이 있는 작업 폴더를 기준으로 해석했습니다. 따라서 `dinav/1.png`처럼 작업 폴더 안에 있는 숫자 파일은 포함합니다. `m1.png`, `c1.mov`처럼 축약된 이름은 기존 페이지의 참조로 소속을 확인했습니다.

작업 폴더 밖의 `1.jpg`, `1.gif`, `3.1.webp`, `photo1.jpg`, `t6.jpg` 등의 범용 이름, `Screenshot…`, `artboard 1.png`, macOS 관리 파일은 제외했습니다. 숫자 파일이 기존 페이지에서 사용되더라도 이번 “이름이 붙은 자료만”이라는 선별 기준에 따라 제외했습니다. 따라서 이 폴더는 기존 사이트 전체를 복제한 묶음이 아닙니다.

`manifest.json`에 원본 경로, 복사 경로, 분류 근거, 바이트 수, SHA-256, 이미지 픽셀 크기와 프레임 수를 기록합니다. 제외 목록은 [CSV](../docs/assets-not-copied.csv)에서도 확인할 수 있습니다. 이미지 크기는 파일의 픽셀 치수이며 인쇄 적합성을 판정한 값은 아닙니다.

기존 HTML 일부에는 `pixelsLayout.png`/실제 `pixelslayout.png`, `pt-1.JPG`/실제 `pt-1.jpg` 같은 대소문자 차이가 있습니다. 복사본은 디스크에 있는 실제 이름을 보존합니다. 추후 콘텐츠 이관 시 manifest의 경로를 사용합니다.

`tree/treesketch.png`는 원본부터 확장자와 실제 형식이 다릅니다. `file` 검사에서 HEIF/HEVC 이미지로 식별됐습니다. 원본 그대로 복사했으며, 이미지 메타데이터를 읽지 못한 사유를 manifest에 기록했습니다. 사이트에서 사용할 때 지원 형식으로 변환할지 별도로 결정할 수 있습니다.

추가 자료: [han · 한글 타이프세팅 실험집](han/README.md). 별도 목록은 `han/manifest.json`에 있으며 위의 기존 143개 집계에는 포함하지 않습니다.

추가 자료(2026-12-09): [AKL 원본 웹사이트 포트폴리오](akl/README.md). 4K 화면 13장·상세 2장·초기 구상 2장과 소개문/캡션/참고 자료. 별도 manifest로 관리하며 기존 에셋 집계에는 포함하지 않습니다.
