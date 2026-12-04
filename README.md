<div align="center">

# 🎵 Modify Music Title
**폴더 내 음악 파일 이름을 일괄 정리하는 Python CLI · PyQt5 GUI 유틸리티**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=flat-square&logo=qt&logoColor=white)
![eyed3](https://img.shields.io/badge/Metadata-eyed3-1F2937?style=flat-square)

<p><strong>📅 <code>2018.12.22</code></strong></p>

</div>

---

## 📸 실행 화면

| v1. CLI 실행 화면 | v2. PyQt5 GUI 실행 화면 |
| :---: | :---: |
| ![CLI 실행 화면](screenshots/cli.png) | ![GUI 실행 화면](screenshots/gui.png) |

---

## 📌 프로젝트 소개

트랙 번호가 붙어 있거나 `아티스트-제목` 사이 공백·순서가 제각각인 다수의 음악 파일 이름을 폴더 단위로 일괄 정리하기 위해 제작했습니다. 초기 콘솔 CLI 버전(`modify_music_title.py`)에서 시작해, 폴더 선택 · 트리 미리보기 · **MP3 ID3 메타데이터(`eyed3`) 연동**을 지원하는 PyQt5 GUI 버전(`modify_music_title_gui.py`)으로 확장했습니다.

---

## 🛠 기술 스택

| 구분 | 기술 | 사용 목적 |
| :--- | :--- | :--- |
| **Language** | Python 3.x | 파일명 문자열 가공 및 일괄 변환 로직 |
| **GUI (v2)** | PyQt5 (`QTreeWidget`, `QFileDialog`) | 폴더 탐색, 모드 선택, 변경 전후 미리보기 및 적용 UI |
| **Metadata (v2)** | `eyed3` | MP3 파일 내 ID3 태그(`artist`, `title`) 추출 |
| **Standard Library** | `os`, `sys`, `time` | 폴더 목록 조회(`os.listdir`) 및 이름 일괄 변경(`os.rename`) |

---

## ⚙️ 버전별 기능 및 작동 흐름

### v1. CLI (`modify_music_title.py`)
1. 폴더 경로 입력 후 아래 3가지 기능 중 번호를 선택해 즉시 파일명을 변경합니다.
   - **1. `-` 앞뒤 공백 추가**: `01.IU-Blueming.mp3` → `01.IU - Blueming.mp3`
   - **2. 앞부분 글자 자르기**: `001. SG워너비 - 내사람` (5 입력) → `SG워너비 - 내사람`
   - **3. 아티스트 · 제목 순서 변경**: `IU - Blueming.mp3` (4 입력) → `Blueming - IU.mp3`

### v2. PyQt5 GUI (`modify_music_title_gui.py`)
1. `QFileDialog`로 폴더를 선택하면 내부 파일과 `eyed3.load()`로 읽은 제목·아티스트 태그를 `QTreeWidget`에 표시합니다.
2. **Mode 1~3** (CLI와 동일) 외에 **Mode 4 (ID3 태그 기반 생성)** 를 선택하면 `아티스트 - 제목` 형태로 새 파일명을 자동 조합합니다.
3. 트리 위젯에서 변경 결과를 먼저 미리본 뒤 적용 버튼을 눌러 `os.rename`을 일괄 실행합니다.

---

## 📂 프로젝트 구조

```text
├── modify_music_title.py       # v1. 콘솔 CLI 버전
├── modify_music_title_gui.py   # v2. PyQt5 + eyed3 GUI 버전
├── screenshots/                # CLI(cli.png) · GUI(gui.png) 실행 화면 캡처
└── README.md
```

---

## 🚀 실행 방법

```bash
# v1 CLI
python modify_music_title.py

# v2 GUI
pip install PyQt5 eyed3
python modify_music_title_gui.py
```

> ⚠️ `os.rename`으로 실제 파일 이름을 즉시 변경하므로, 중요한 음원은 복사본 폴더에서 먼저 테스트한 뒤 사용하는 것을 권장합니다.
