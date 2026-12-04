<div align="center">

# 🎵 Modify Music Title
**폴더 내 음악 파일 이름을 규칙에 맞게 일괄 정리하는 Python CLI 유틸리티**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-1F2937?style=flat-square)


<p><strong>📅 최초 개발: <code>2019.12.27</code></strong></p>

</div>

---

## 📸 실행 화면

<div align="center">
  <img src="screenshots/cli.png" alt="실행 화면" width="760" />

<p><strong>📅 최초 개발: <code>2019.12.27</code></strong></p>

</div>

---

## ✨ 지원 기능

| 번호 | 기능 | 동작 방식 |
| :---: | :--- | :--- |
| **1** | **`-` 앞뒤 공백 추가** | 파일명의 첫 번째 `-` 앞뒤에 공백을 넣어 `아티스트 - 제목` 형태로 정리 |
| **2** | **앞부분 글자 자르기** | 트랙 번호·공백 등 파일명 앞쪽의 지정한 글자 수만큼 일괄 제거 |
| **3** | **아티스트 · 제목 순서 변경** | ` - ` 구분자와 확장자 길이를 기준으로 앞뒤 순서를 맞바꿈 |

---

## 🚀 실행 방법

```bash
python modify_music_title.py
```

1. 음악 파일이 들어 있는 폴더 경로를 입력합니다.
2. 적용할 작업 번호(`1`~`3`)를 선택합니다.

> ⚠️ `os.rename`으로 파일 이름을 즉시 변경하므로, 중요한 파일은 백업 후 테스트하는 것을 권장합니다.