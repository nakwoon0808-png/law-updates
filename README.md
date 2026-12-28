# 바뀐 법 월간 확인

매월 1일 GitHub Actions가 관심 법령 15개의 공포일과 시행일을 확인하고, 바뀐 것을 `docs/laws.json`에 쌓습니다. AI, 데이터베이스, API 키를 쓰지 않습니다.

- 법령 목록: `update.py`의 `LAWS`
- 화면: `docs/index.html` (GitHub Pages의 `main` 브랜치 `/docs`)
- 자료: [legalize-kr](https://github.com/legalize-kr/legalize-kr). 국가법령정보센터 자료를 옮긴 비공식 저장소이므로 늦거나 빠질 수 있습니다. 실제 사건에서는 [국가법령정보센터](https://www.law.go.kr)의 원문을 확인하세요.
