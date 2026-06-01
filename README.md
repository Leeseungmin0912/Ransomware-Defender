# 🛡️ Anti-Ransomware Honeytoken (경량 EDR 봇)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Windows API](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Telegram API](https://img.shields.io/badge/Telegram_API-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)

## 📌 프로젝트 소개
**Anti-Ransomware Honeytoken**은 파이썬을 활용하여 유저 모드(User Mode)에서 동작하는 **랜섬웨어 행위 탐지(Behavior-based Detection) EDR 시스템**입니다. 

기존 시그니처 기반 백신의 한계를 극복하기 위해 **허니토큰(Honeytoken)** 전략을 도입했습니다. 사용자가 건드리지 않는 '미끼 파일'을 시스템 내에 배치하고, 해당 파일에 수정이나 암호화 시도가 발생할 경우 이를 랜섬웨어의 행위로 간주하여 즉시 의심 프로세스를 수색하고 보안 담당자에게 실시간 알림을 전송합니다.

---

## 🚀 주요 기능 (Key Features)

* 🍯 **허니토큰(Honeytoken) 기반 필터링:** * 파일 시스템 전체가 아닌 '지정된 미끼 파일'의 훼손 이벤트만 필터링하여 감지합니다. 
  * 이를 통해 정상적인 파일 작업이 차단되는 **오탐(False Positive)을 획기적으로 최소화**했습니다.
* 🔎 **의심 프로세스 수색 (Process Tracking):** * 파일 훼손 감지 즉시 `psutil`을 활용하여 시스템 메모리 상의 프로세스를 스캔합니다.
  * 안전한 프로세스(화이트리스트)를 제외한 의심 프로세스(`PID`, `Name`)를 식별하여 사살(Kill)을 준비합니다.
* 🚨 **실시간 인시던트 관제 (Real-time Alerting):** * Telegram Bot API를 비동기로 연동하여, 침해 사고 발생 시 스마트폰으로 즉각적인 비상 사이렌(메시지)을 전송합니다.

---

## 🏗️ 작동 시나리오 (Workflow)

1. **[미끼 투척]** 지정된 경로에 사용자 접근이 없는 가짜 문서 파일(`test1.txt` 등)을 배치합니다.
2. **[실시간 감시]** 백그라운드 쓰레드에서 `watchdog`이 해당 디렉토리의 I/O 이벤트를 24시간 모니터링합니다.
3. **[랜섬웨어 침투]** 랜섬웨어(또는 인가되지 않은 프로세스)가 미끼 파일을 암호화하거나 변조합니다.
4. **[방어 및 알림]** 즉시 훼손을 감지하고, 방어 모듈이 작동하며 Telegram으로 인시던트 리포트를 발송합니다.

---

## 🛠️ 기술 스택 (Tech Stack)
* **Language:** Python 3
* **Libraries:** * `watchdog` (파일 시스템 이벤트 모니터링)
  * `psutil` (운영체제 프로세스 및 시스템 리소스 제어)
  * `requests` (Telegram REST API 통신)

---

## ⚙️ 로컬 실행 및 테스트 방법 (How to Run)

1. 저장소를 클론합니다.
```bash
git clone [https://github.com/사용자이름/Ransomware-Defender.git](https://github.com/사용자이름/Ransomware-Defender.git)
cd Ransomware-Defender
```
2. 필요 라이브러리를 설치합니다.
```bash
pip install watchdog psutil requests
```
3. main.py 파일 내의 경로 및 API 키를 본인 환경에 맞게 수정합니다.
```python
TARGET_DIR = r"C:\Users\본인PC\Desktop"
HONEYTOKEN_FILE = r"C:\Users\본인PC\Desktop\test1.txt"
TELEGRAM_BOT_TOKEN = "당신의_텔레그램_토큰"
TELEGRAM_CHAT_ID = "당신의_챗_ID"
```
4. 애플리케이션을 실행하고 미끼 파일을 직접 수정하여 탐지 테스트를 진행합니다.
```bash
python main.py
```
---

### 🚀 깃허브 업로드 마무리 명령어

`README.md` 작성을 완료하고 저장하셨다면, 파이참 터미널 창에 아래 명령어를 순서대로 입력하여 깃허브에 밀어 넣어주세요!

```bash
git add .
git commit -m "Docs: README.md 작성 및 포트폴리오용 프로젝트 설명 추가"
git push origin main