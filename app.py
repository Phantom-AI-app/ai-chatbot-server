import json
from flask import Flask, request, jsonify
import time
from datetime import datetime
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

app = Flask(__name__)

# --- 1. Ollama 모델 로드 ---
try:
    print("=" * 60)
    print("🚀 Ollama 모델을 로드합니다...")
    print("=" * 60)
    
    llm = OllamaLLM(
        model="phantom-eeve-korean", 
        base_url="http://localhost:11434"
    )
    
    # 모델 정보 확인
    import requests
    try:
        model_info = requests.get("http://localhost:11434/api/tags").json()
        for model in model_info.get('models', []):
            if 'phantom-eeve-korean' in model['name']:
                size_gb = model.get('size', 0) / 1e9
                print(f"📦 모델: {model['name']}")
                print(f"📏 크기: {size_gb:.2f} GB")
                print(f"📅 수정일: {model.get('modified_at', 'N/A')}")
    except Exception as e:
        print(f"⚠️  모델 정보 조회 실패: {e}")
    
    # 테스트 호출
    print("\n🔍 모델 테스트 중...")
    test_start = time.time()
    llm.invoke("안녕")
    test_time = (time.time() - test_start) * 1000
    
    print(f"✅ 모델 로드 성공!")
    print(f"⚡ 테스트 응답 시간: {test_time:.0f}ms")
    print(f"💡 GPU 사용 여부: Ollama 로그 확인")
    print("=" * 60)
    
except Exception as e:
    print(f"❌ 오류: Ollama 모델 로드에 실패했습니다.")
    print(f"   상세: {e}")
    print("   확인사항:")
    print("   1. Ollama 서버 실행 여부: ollama serve")
    print("   2. 모델 존재 여부: ollama list")
    print("=" * 60)
    llm = None

# --- 2. 프롬프트 템플릿 정의 ---
template = """
<보안 통계 요약>
{security_summary}
</보안 통계 요약>

<최근 악성코드 탐지 상세 내역 (최대 3-5건)>
{malware_details}
</최근 악성코드 탐지 상세 내역>

<최근 피싱 탐지 상세 내역 (최대 3-5건)>
{phishing_details}
</최근 피싱 탐지 상세 내역>

<이전 대화 기록>
{chat_history}
</이전 대화 기록>

사용자 질문: {user_question}
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["security_summary", "malware_details", "phishing_details", "chat_history", "user_question"]
)

# --- 3. API 엔드포인트 구현 ---
@app.route('/api/chat/message', methods=['POST'])
def chat_message():
    """
    Spring Boot 서버로부터 챗봇 메시지를 받아 AI 응답을 반환합니다.
    """
    start_time = time.time()
    
    # 1. 모델 로드 상태 확인
    if llm is None:
        return jsonify({"error": "Ollama 모델이 로드되지 않았습니다. 서버 로그를 확인하세요."}), 500

    # 2. Spring 서버로부터 데이터 파싱
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "잘못된 요청: JSON 데이터가 없습니다."}), 400
            
        user_question = data.get('message', '')
        user_context = data.get('user_context', {})
        conversation_context = data.get('conversation_context', {})
        conversation_id = data.get('conversation_id')

        if not user_question:
            return jsonify({"error": "잘못된 요청: 'message' 필드가 비어있습니다."}), 400
        
        if not conversation_id:
            return jsonify({"error": "잘못된 요청: 'conversation_id' 필드가 필요합니다."}), 400

    except Exception as e:
        return jsonify({"error": f"요청 데이터 파싱 오류: {str(e)}"}), 400

    # 3. LangChain 및 Ollama 호출
    try:
        chain = prompt | llm
        
        # 1. 보안 통계 요약 포맷
        security_summary_data = {
            "malware_stats": user_context.get("malware_stats", {}),
            "phishing_stats": user_context.get("phishing_stats", {}),
            "recent_activity": user_context.get("recent_activity", {})
        }
        formatted_summary = json.dumps(security_summary_data, indent=2, ensure_ascii=False)
        
        # 2. 악성코드 상세 내역 포맷
        malware_logs = user_context.get("recent_malware_logs", [])
        formatted_malware_details = "\n".join([
            f"- 탐지명: {log.get('threat_name', 'N/A')}, 앱: {log.get('target_package_name', 'N/A')}, 시간: {log.get('detected_at', 'N/A')}"
            for log in malware_logs
        ])
        if not formatted_malware_details:
            formatted_malware_details = "최근 탐지된 악성코드 없음."

        # 3. 피싱 상세 내역 포맷
        phishing_logs = user_context.get("recent_phishing_logs", [])
        formatted_phishing_details = "\n".join([
            f"- 유형: {log.get('source_type', 'N/A')}, 내용: \"{log.get('text_content', 'N/A')[:30]}...\", 시간: {log.get('detected_at', 'N/A')}"
            for log in phishing_logs
        ])
        if not formatted_phishing_details:
            formatted_phishing_details = "최근 탐지된 피싱 없음."

        # 4. 이전 대화 기록 포맷
        formatted_history = format_chat_history(conversation_id)

        print(f"\n{'='*60}")
        print(f"📨 챗봇 요청 수신")
        print(f"{'='*60}")
        print(f"👤 사용자: {user_question}")
        print(f"🆔 대화 ID: {conversation_id}")
        print(f"📜 대화 기록: {len(conversation_store.get(conversation_id, []))}턴")
        print(f"{'='*60}")

        # AI 모델 호출
        llm_start = time.time()
        response_text = chain.invoke({
            "security_summary": formatted_summary,
            "malware_details": formatted_malware_details,
            "phishing_details": formatted_phishing_details,
            "chat_history": formatted_history,
            "user_question": user_question
        })
        llm_time = (time.time() - llm_start) * 1000
        
        end_time = time.time()
        response_time_ms = (end_time - start_time) * 1000
        
        print(f"\n{'='*60}")
        print(f"🤖 AI 응답 생성 완료")
        print(f"{'='*60}")
        print(f"💬 답변: {response_text.strip()[:100]}...")
        print(f"⚡ LLM 시간: {llm_time:.0f}ms")
        print(f"⏱️  총 시간: {response_time_ms:.0f}ms")
        print(f"{'='*60}\n")

        # 대화 저장
        save_conversation(conversation_id, user_question, response_text.strip())

        # 4. Spring 서버로 응답 반환
        response = {
            "response": response_text.strip(),
            "category": "ai_generated",
            "conversationId": conversation_id,
            "suggestedActions": "피싱이란?, 내 폰 보안 상태 어때?",
            "responseTime": response_time_ms
        }
        return jsonify(response)

    except Exception as e:
        print(f"❌ AI 응답 생성 중 오류 발생: {e}")
        return jsonify({"error": f"AI 응답 생성 중 오류 발생: {str(e)}"}), 500

# 메모리 캐시
conversation_store = {}

def get_conversation_history(conversation_id):
    """메모리의 대화 기록을 반환"""
    return conversation_store.get(conversation_id, [])

def save_conversation(conversation_id, user_msg, bot_msg):
    """현재 대화를 메모리에 저장"""
    if conversation_id not in conversation_store:
        conversation_store[conversation_id] = []
    conversation_store[conversation_id].append({
        "user": user_msg,
        "bot": bot_msg,
        "timestamp": datetime.now().isoformat()
    })

def format_chat_history(conversation_id):
    """메모리에 저장된 현재 세션의 대화 기록만 포맷팅"""
    memory_history = get_conversation_history(conversation_id)
    return "\n".join([f"사용자: {h.get('user')}\n팬텀: {h.get('bot')}" for h in memory_history]) if memory_history else "아직 대화를 나누지 않았습니다."

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "Chatbot AI server is running."}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)
