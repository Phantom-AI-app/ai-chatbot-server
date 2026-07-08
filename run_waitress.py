from waitress import serve
from app import app
import logging
import os

# 로그 디렉토리 확인
os.makedirs('logs', exist_ok=True)

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler('logs/waitress.log'),
        logging.StreamHandler()
    ]
)

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Phantom AI Chatbot Server (Waitress)")
    print("=" * 60)
    print("📍 주소: http://0.0.0.0:5003")
    print("🧵 스레드: 8개")
    print("📝 로그: logs/waitress.log")
    print("⏱️  타임아웃: 120초")
    print("=" * 60)
    
    serve(
        app,
        host='0.0.0.0',
        port=5003,
        threads=8,  # 동시 처리 스레드 수
        channel_timeout=120,  # LLM 응답 대기 시간
        cleanup_interval=30,
        asyncore_use_poll=True  # Windows 성능 최적화
    )