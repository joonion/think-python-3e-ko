# Think Python 3판

**Think Python, 3rd Edition** — 한국어 번역판

이 프로젝트는 Allen B. Downey가 집필한 프로그래밍 입문서 『Think Python 3판』의 한국어 번역 프로젝트이다.

독자가 Jupyter 노트북 한 곳에서 본문을 읽고, Python 예제를 실행하고, 연습문제를 풀며 프로그래밍을 배울 수 있도록 교재를 한국어로 옮긴다.

## 원저작물

- 원저자 — Allen B. Downey
- [원서 소개](https://greenteapress.com/wp/think-python-3rd-edition/)
- [원서 웹판](https://allendowney.github.io/ThinkPython/)
- [원본 노트북 저장소](https://github.com/AllenDowney/ThinkPythonSolutions)

## 한국어 번역판

- 번역자 — [주니온 (@joonion)](https://github.com/joonion)
- [번역본 저장소](https://github.com/joonion/think-python-3e-ko)
- [번역 시작 기준 커밋](https://github.com/AllenDowney/ThinkPythonSolutions/commit/c7a3d84548c9338643eef81daa2bfbe36d947dab)
- [장별 노트북 원고](soln/) — 본문, 실행 가능한 코드, 연습문제와 해설을 담고 있다.

## 저작권 및 라이선스

원서 웹판은 [크리에이티브 커먼즈 저작자표시-비영리-동일조건변경허락 4.0 국제 라이선스(CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)로 공개되었다. 원서 본문의 한국어 번역에는 같은 조건을 적용한다. [원서의 라이선스 표기](https://allendowney.github.io/ThinkPython/)

원본 소스 저장소에 포함된 MIT 라이선스와 저작권 고지는 [LICENSE](LICENSE)에서 확인할 수 있다.

이 프로젝트는 독립적으로 진행하는 비공식 한국어 번역 프로젝트이다.

## 로컬 미리보기 및 검증

Python 3.12 환경에서 저장소 루트의 다음 명령으로 Jupyter를 실행한다.

```sh
python -m pip install -r requirements.txt
python -m jupyter notebook
```

브라우저에서 `soln/`의 장별 노트북을 연다. `chap00.ipynb`는 머리말이고 `chap01.ipynb`부터 본편이 시작된다. 일부 예제를 실행하려면 외부 데이터나 모듈을 내려받을 수 있어야 한다.

개발용 의존성을 설치하면 저장된 출력과 전체 장의 실행 결과를 검증할 수 있다.

```sh
python -m pip install -r requirements-dev.txt
make tests
```

### 한국어 HTML 미리보기

같은 환경에서 다음 명령을 실행하고 브라우저에서 <http://localhost:8000/>을 연다.

```sh
make html
python -m http.server 8000 --bind 127.0.0.1 --directory _build/html
```

목차에서 머리말과 1~19장을 열 수 있다. 미리보기는 원고에 저장된 예제 출력과 해설을 사용한다. 원고나 스타일을 수정하면 `make html`을 다시 실행한다.

한글과 제목에는 Pretendard, 본문의 라틴 문자에는 Source Serif 4, 코드와 텍스트 출력에는 JuliaMono를 쓴다. 글꼴 파일과 각 라이선스는 [웹판 서체 디렉터리](web/static/fonts/)에 있다.

## 한국어 웹판 배포

[한국어 웹판](https://think-python-3e-ko.joonion.com)은 Cloudflare Pages에서 제공한다. [단축 주소](https://joonion.com/think-python-3e-ko)로도 접속할 수 있다.

`korean`에 푸시하면 GitHub Actions가 Python 3.12로 세 운영체제에서 노트북을 검증하고 Linux에서 `make html`로 웹판을 만든다. 모든 검증이 통과하면 해당 커밋의 `_build/html`을 Cloudflare Pages의 `think-python-3e-ko` 프로젝트에 게시한다. 같은 커밋을 다시 게시하려면 Actions에서 `tests` 워크플로의 `korean` 브랜치를 선택하고 `publish`를 켜서 실행한다. 배포 작업은 저장소 시크릿 `CLOUDFLARE_ACCOUNT_ID`와 `CLOUDFLARE_API_TOKEN`을 사용한다.

`update.py`는 원서 출판용 스크립트이며 별도 저장소의 빌드와 푸시를 수행한다. 한국어판 미리보기에는 `make html`을 사용한다.

## 번역 환경 및 생성형 AI 활용

Jupyter 노트북에서 원문과 번역문을 대조하고 Python 예제를 실행해 설명과 결과가 일치하는지 확인한다. 번역과 퇴고에 Codex를 활용하며, 최종 원고는 번역자가 검토한다.
