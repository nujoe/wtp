# 작업 안내

- 작업 시작·재개 시 `CURRENT.md`에서 현황을 확인한다.
- 프로젝트 의도와 사용자 역할은 `README.md`를 읽는다. 관련 자료조사는 필요할 때만 `docs/web-to-print-research.md`를 읽는다.
- 사용자가 레이아웃과 HTML·CSS의 직접 편집을 담당한다. 사용자 요청 없이 시각 디자인, 간격, 배치, 색상, 폰트를 변경하지 않는다.
- 확정 폰트 방향은 굴림체. 사용자가 제공한 googlefonts/gulim 저장소의 GulimChe를 `static/fonts/gulim/`에 포함하고 CSS의 `WTP GulimChe` 별칭으로 연결했다. 출처·라이선스는 같은 폴더에 보관한다. 영문 Menlo는 사용자 검토 후보이며 확정하거나 기본값으로 적용하지 않는다. 실제 폰트 로드와 fallback을 구분해 보고한다.
- 에이전트는 가상환경, Flask, 콘텐츠 저장, JavaScript 동작, 출력 기능 등의 기술 작업을 요청된 범위에서 담당한다. 세팅 요청을 CMS나 사이트 전체 구현으로 확대하지 않는다.
- 의미 있는 작업 완료·변경·중단 시 `CURRENT.md`를 갱신하고 구현과 실제 검증, 미정 사항을 구분한다. 원래 의도와 사용자 파일을 보존한다.
- Python 작업에는 프로젝트의 `.venv/bin/python`을 사용한다. 전역 Python 환경에 패키지를 설치하지 않는다.
- 프로젝트 전용 Git 저장소와 origin https://github.com/nujoe/wtp.git를 사용한다. 상위 홈 디렉터리의 Git 저장소를 프로젝트 저장소로 취급하거나 거기서 커밋·푸시하지 않는다.
