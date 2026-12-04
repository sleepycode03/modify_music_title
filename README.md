<div align="center">

# 🎵 Modify Music Title
**폴더 내 음악 파일 이름을 규칙에 맞게 일괄 정리하는 Python CLI 유틸리티**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-1F2937?style=flat-square)

<p><strong>📅 <code>2019.12.27</code></strong></p>

</div>

---

## 📸 실행 화면

<div align="center">
  <img src="screenshots/cli.png" alt="실행 화면" width="760" />
</div>

---

## 📌 프로젝트 소개

트랙 번호가 붙어 있거나 `아티스트-제목` 사이 공백·순서가 제각각인 다수의 음악 파일 이름을, 지정한 폴더 단위로 한 번에 정리하기 위해 만든 **Python 파일 일괄 처리 CLI 도구**입니다.

---

## 🛠 기술 스택

| 구분 | 기술 | 사용 목적 |
| :--- | :--- | :--- |
| **Language** | Python 3.x | 문자열 슬라이싱·인덱싱 및 CLI 제어 흐름 |
| **Standard Library** | `os`, `sys`, `time` | 폴더 내 파일 목록 조회(`os.listdir`) 및 이름 일괄 변경(`os.rename`) |

---

## ⚙️ 작동 흐름 및 지원 기능

1. **대상 폴더 입력 (`main`)**
   - 음악 파일들이 들어 있는 폴더 경로(마지막 `/` 제외)를 입력받아 `os.listdir`로 현재 파일 목록을 확인합니다.
2. **작업 선택 (`1` ~ `3`) 및 일괄 변환**

| 번호 | 기능 | 처리 방식 (`choose1` ~ `choose3`) | 변환 예시 |
| :---: | :--- | :--- | :--- |
| **1** | **`-` 앞뒤 공백 추가** | 파일명에서 첫 `-` 위치를 찾아 앞뒤에 공백 1칸씩 삽입 | `01.IU-Blueming.mp3` → `01.IU - Blueming.mp3` |
| **2** | **제목 앞부분 자르기** | 입력받은 글자 수(`get_Index`)만큼 앞쪽 문자열 슬라이싱 제거 | `001. SG워너비 - 내사람` (5 입력) → `SG워너비 - 내사람` |
| **3** | **아티스트 · 제목 순서 변경** | ` - ` 구분자와 확장자 길이(`Format_count`, `.` 포함)를 기준으로 앞뒤 위치 교환 | `IU - Blueming.mp3` (4 입력) → `Blueming - IU.mp3` |

3. **연속 작업 루프**
   - 하나의 작업이 끝난 뒤 `다시 사용하시겠습니까?(yes/no)` 확인을 통해 `1번(공백 추가)` → `2번(앞부분 제거)` → `3번(순서 변경)`을 이어서 적용할 수 있습니다.

---

## 📂 프로젝트 구조

```text
├── modify_music_title.py   # 폴더 탐색 및 3가지 파일명 일괄 변환 CLI 스크립트
├── screenshots/cli.png     # 실제 실행 화면 캡처
└── README.md
```

---

## 🚀 실행 및 사용 방법

```bash
python modify_music_title.py
```

1. 음악 파일이 모여 있는 폴더 경로를 입력합니다.
2. 적용할 기능 번호(`1`~`3`)와 필요한 추가 입력값(자르기 글자 수 또는 확장자 길이)을 입력합니다.

> ⚠️ `os.rename`으로 실제 파일 이름을 즉시 변경하므로, 중요한 음원은 복사본 폴더에서 먼저 테스트한 뒤 사용하는 것을 권장합니다.
