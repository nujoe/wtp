**프로젝트 굴림체**

- 출처: [googlefonts/gulim](https://github.com/googlefonts/gulim)
- 기준 커밋: `012723a8d5b6a6dc920330f26d165422c3014fd6`
- 원본 경로: `fonts/ttf/hinted/gulimche-Regular.ttf`
- 내부 패밀리명: `GulimChe`, 스타일: `Regular`
- CSS 별칭: `WTP GulimChe`
- 저자·라이선스: [AUTHORS.txt](AUTHORS.txt), [OFL.txt](OFL.txt)
- 원본·파생 파일 정보와 해시: [source.json](source.json)

`gulimche-Regular.ttf`는 위 커밋의 원본을 그대로 보관한 파일입니다. `gulimche-Regular.woff2`는 이를 fontTools로 압축한 웹용 파일입니다. 글리프를 제거하거나 글자 모양을 편집하지 않았습니다. CSS는 WOFF2를 먼저 사용하고 TTF를 대체 형식으로 연결합니다.

크기: TTF 4,711,304바이트 → WOFF2 1,894,316바이트. 변환 전후의 폰트 이름, 문자 매핑, 글자 폭, post 테이블이 같은지 확인했습니다. 원본 TTF와 라이선스·저자 파일은 저장소의 Git blob 해시로 확인했습니다.

변환에 사용한 명령(저장소 루트 기준):

```sh
uvx --from 'fonttools[woff]' fonttools ttLib.woff2 compress static/fonts/gulim/gulimche-Regular.ttf -o static/fonts/gulim/gulimche-Regular.woff2
```

fontTools는 변환용 도구이며 Flask 앱의 실행 의존성이 아닙니다. 원본 포트폴리오 에셋 143개의 manifest는 기존 복사 기록으로 유지합니다. 이번에 받은 폰트는 이 폴더의 `source.json`에 따로 기록합니다.

저장소에는 `Gulim`과 `GulimChe`가 모두 있습니다. 이번 연결은 기존 프로젝트의 굴림체 선택에 따라 `GulimChe`를 사용합니다. 현재 영문도 이 폰트의 글리프를 사용하며, Menlo는 별도로 검토 중인 후보입니다.
