import time
import os
import psutil
import requests
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# ==========================================
# 1. 방어 시스템 설정 (내 컴퓨터에 맞게 수정)
# ==========================================
TARGET_DIR = r"C:\Users\사용자이름\OneDrive\바탕 화면"
HONEYTOKEN_FILE = r"C:\Users\사용자이름\OneDrive\바탕 화면\qwer\미끼파일"

# 텔레그램 봇 정보
TELEGRAM_BOT_TOKEN = "당신의_텔레그램_봇_토큰"
TELEGRAM_CHAT_ID = "당신의_텔레그램_챗_아이디"

SAFE_PROCESSES = ['python.exe', 'explorer.exe', 'System', 'svchost.exe']


# ==========================================
# 2. 방어 모듈 (알림 및 프로세스 사살)
# ==========================================
def send_telegram_alert(message):
    """해킹 시도 감지 시 텔레그램으로 비상 사이렌을 보냅니다."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("📱 [텔레그램] 비상 알림 발송 완료!")
        else:
            print(f"📱 [텔레그램 실패] 에러 코드: {response.status_code}")
    except Exception as e:
        print(f"📱 [텔레그램 에러] {e}")


def kill_ransomware_suspect(file_path):
    print(f"🔎 [{file_path}] 주변의 수상한 프로세스를 수색합니다...")
    suspects_found = []

    for proc in psutil.process_iter(['pid', 'name', 'exe']):
        try:
            if proc.info['name'] in SAFE_PROCESSES:
                continue
            # 실제 사살 로직은 주석 처리해둡니다. (안전상의 이유)
            # proc.kill()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass


# ==========================================
# 3. 미끼 감시 센서 (CCTV)
# ==========================================
class HoneytokenHandler(FileSystemEventHandler):

    def trigger_defense(self, event_path):
        if event_path.lower() == HONEYTOKEN_FILE.lower():
            print(f"\n🚨🚨 [비상] 미끼 파일 방어벽이 뚫렸습니다!: {event_path} 🚨🚨")

            # 1. 즉시 스마트폰으로 해킹 감지 알림 발송
            alert_msg = (
                "🚨 *[Anti-Ransomware 비상 알림]* 🚨\n\n"
                "시스템 내에서 랜섬웨어 의심 행위가 감지되었습니다!\n"
                f"📎 *훼손된 미끼 파일:* `{event_path}`\n\n"
                "즉시 방어 프로세스 수색을 시작합니다."
            )
            send_telegram_alert(alert_msg)

            # 2. 범인 찾기 및 사살 로직 가동
            kill_ransomware_suspect(event_path)

    def on_modified(self, event):
        if not getattr(event, 'is_directory', False):
            self.trigger_defense(event.src_path)

    def on_deleted(self, event):
        if not getattr(event, 'is_directory', False):
            self.trigger_defense(event.src_path)

    def on_moved(self, event):
        if not getattr(event, 'is_directory', False):
            dest_path = getattr(event, 'dest_path', '')
            if event.src_path.lower() == HONEYTOKEN_FILE.lower() or dest_path.lower() == HONEYTOKEN_FILE.lower():
                self.trigger_defense(HONEYTOKEN_FILE)


# ==========================================
# 4. 프로그램 실행 엔진
# ==========================================
def start_monitoring():
    if not os.path.exists(TARGET_DIR):
        print("❌ 감시할 폴더가 없습니다. 경로를 확인해주세요.")
        return

    event_handler = HoneytokenHandler()
    observer = Observer()
    observer.schedule(event_handler, TARGET_DIR, recursive=True)

    observer.start()
    print(f"🛡️ [Anti-Ransomware] [{TARGET_DIR}] 폴더 내 미끼 파일({os.path.basename(HONEYTOKEN_FILE)}) 방어 태세 돌입!")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("🛑 방어 시스템 작동 중지")
    observer.join()


if __name__ == "__main__":
    start_monitoring()