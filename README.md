# 🚀 Phantom Security AI Chatbot Server

  

> **보안 전문가처럼 정확하지만, 친구처럼 쉽게** 설명하는 모바일 보안 AI 챗봇 서버

  

팬텀 모바일 보안 플랫폼의 **AI 챗봇 서버** - 사용자의 핸드폰을 지켜주는 똑똑한 보안 전문가 챗봇입니다.

  

---

  

## 📑 목차

- [프로젝트 개요](#프로젝트-개요)

- [주요 기능](#주요-기능)

- [기술 스택](#기술-스택)

- [프로젝트 구조](#프로젝트-구조)

- [파일 상세 설명](#파일-상세-설명)

- [시스템 아키텍처](#시스템-아키텍처)

- [설치 및 실행](#설치-및-실행)

- [API 문서](#api-문서)

- [데이터 흐름](#데이터-흐름)

- [성능 최적화](#성능-최적화)

- [문제 해결](#문제-해결)

- [향후 개선 사항](#향후-개선-사항)

  

---

  

## 프로젝트 개요

  

### 🎯 목표

Phantom Security는 모바일 보안 위협에 대해 사용자에게 **친근하면서도 정확한** 조언을 제공하는 AI 챗봇 서버입니다.

  

### 👻 팬텀의 역할

- 🛡️ **보안 상담가**: 악성코드, 피싱, 스미싱 등 보안 위협 설명

- 📊 **실시간 분석가**: 사용자의 디바이스 보안 통계 분석

- 💬 **친근한 조언자**: 기술 용어를 쉽게 설명하는 친구 톤

  

### 📱 시스템 아키텍처

```

┌─────────────────┐

│ Android App │

│ (사용자 UI) │

└────────┬────────┘

│ HTTP (REST API)

▼

┌─────────────────────────────────────┐

│ Spring Boot Server (포트 8080) │

│ (데이터 수집 & 비즈니스 로직) │

└────────┬────────────────────────────┘

│ HTTP (REST API)

▼

┌─────────────────────────────────────┐

│ Flask Chatbot Server (포트 5003) │ ◀━━ This Project

│ (AI 응답 생성) │

└────────┬────────────────────────────┘

│ HTTP (REST API)

▼

┌─────────────────────────────────────┐

│ Ollama (포트 11434) │

│ (LLM 실행 엔진) │

├─────────────────────────────────────┤

│ phantom-eeve-korean Model │

│ (한국어 최적화 모델) │

└─────────────────────────────────────┘

```

  

---

  

## 주요 기능

  

### 1️⃣ **실시간 보안 상담**

- 사용자의 질문에 대해 AI가 실시간으로 응답

- 보안 통계와 최근 탐지 로그를 컨텍스트로 활용

- 응답 시간 추적 및 로깅

  

### 2️⃣ **컨텍스트 기반 응답**

사용자의 요청과 함께 다음 정보들을 활용:

- 📊 **보안 통계** (악성코드 탐지 수, 피싱 시도 등)

- 🚨 **최근 악성코드 탐지 내역** (최대 3-5건)

- 🎣 **최근 피싱 탐지 내역** (최대 3-5건)

- 💭 **대화 기록** (현재 세션의 이전 대화들)

  

### 3️⃣ **대화 메모리 관리**

- 각 사용자의 대화 세션(conversation_id) 별로 독립적인 메모리 유지

- 이전 대화 맥락을 이후 응답에 반영

- 타임스탬프 기반 대화 기록

  

### 4️⃣ **지식 기반 시스템**

내장된 보안 지식:

- 🎣 피싱 & 스미싱 (Phishing & Smishing)

- 😈 악성코드 (Malware) - 바이러스, 트로이 목마, 스파이웨어

- 🔐 랜섬웨어 (Ransomware)

- ⚡ 제로데이 공격 (Zero-day Attack)

- 🛡️ 일반 보안 수칙

  

---

  

## 기술 스택

  

### 🎯 핵심 기술

  

| 계층 | 기술 | 버전 | 역할 |

|-----|------|------|------|

| **Server** | Flask | 3.1.2 | REST API 서버 |

| **AI/LLM** | LangChain | 1.0.5 | LLM 오케스트레이션 |

| **Model** | Ollama | 0.6.0 | LLM 실행 엔진 |

| **LLM** | Eeve (한국어) | - | 핵심 언어 모델 |

| **Computing** | PyTorch | 2.2.2 | 신경망 계산 |

| **NLP** | Transformers | 4.57.1 | 언어 모델 도구 |

| **Embedding** | Sentence-Transformers | 5.1.2 | 문장 벡터화 |

| **Vector DB** | FAISS | 1.12.0 | 유사도 검색 |

| **Cache** | Redis | 7.0.1 | 데이터 캐싱 |

| **Runtime** | Python | 3.10 | 실행 환경 |

  

### 📚 라이브러리 생태계

  

```

LLM Framework: LangChain 1.0.5

├── langchain-ollama

├── langchain-huggingface

└── langchain-community

  

NLP Pipeline: Transformers 4.57.1

├── Tokenizers 0.22.1

└── SafeTensors 0.6.2

  

Neural Network: PyTorch 2.2.2

└── numpy 1.26.4 (호환성 고정)

  

Embeddings: Sentence-Transformers 5.1.2

└── FAISS 1.12.0

  

API Server: Flask 3.1.2

└── Werkzeug 3.1.3

```

  

---

  

## 프로젝트 구조

  

```

ai-chatbot-server/

├── app.py # Flask 서버 메인 파일

├── Modelfile # Ollama 모델 설정 파일

├── ggml-model-Q4_K_M.gguf # Ollama 모델 가중치 파일 (양자화)

├── knowledge_base.md # 보안 지식 데이터베이스

├── requirements.txt # Python 패키지 의존성

├── .venv/ # Python 가상 환경 (제외됨)

├── README.md # 이 파일

└── README_old.md # 이전 버전 (참고용)

```

  

---

  

## 파일 상세 설명

  

### 📄 **app.py** - Flask 서버 메인 파일

  

#### 1. Ollama LLM 초기화

```python

try:

print("Ollama 모델을 로드합니다... (model: phantom-eeve-korean)")

llm = OllamaLLM(

model="phantom-eeve-korean",

base_url="http://localhost:11434"

)

llm.invoke("test") # 모델 로드 확인

print("모델 로드 및 테스트 호출 성공!")

except Exception as e:

print(f"오류: Ollama 모델 로드에 실패했습니다. {e}")

llm = None

```

  

**역할:**

- Ollama 서버 연결 및 모델 로드

- 서버 시작 시 모델 가용성 검증

- 실패 시 graceful error handling

  

#### 2. LangChain 프롬프트 템플릿

```python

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

```

  

**구조:**

- **태그 기반 섹션**: XML 스타일 태그로 명확한 구분

- **변수 주입**: 중괄호 `{}`로 동적 데이터 주입

- **컨텍스트 우선순위**: 통계 → 세부 내역 → 대화 기록 → 질문

  

#### 3. API 엔드포인트

  

**POST /api/chat/message** - 주요 엔드포인트

```python

@app.route('/api/chat/message', methods=['POST'])

def chat_message():

# 1. 모델 로드 상태 확인

if llm is None:

return jsonify({"error": "Ollama 모델이 로드되지 않았습니다."}), 500

  

# 2. Spring 서버로부터 데이터 파싱

data = request.get_json()

user_question = data.get('message', '')

conversation_id = data.get('conversation_id')

# 3. 데이터 검증

if not user_question or not conversation_id:

return jsonify({"error": "필수 필드 누락"}), 400

  

# 4. 보안 데이터 포맷팅

formatted_summary = json.dumps(user_context.get("malware_stats", {}), ...)

formatted_malware_details = "\n".join([...])

formatted_phishing_details = "\n".join([...])

formatted_history = format_chat_history(conversation_id)

  

# 5. LangChain 체인 호출

chain = prompt | llm

response_text = chain.invoke({

"security_summary": formatted_summary,

"malware_details": formatted_malware_details,

"phishing_details": formatted_phishing_details,

"chat_history": formatted_history,

"user_question": user_question

})

  

# 6. 대화 저장 및 응답 반환

save_conversation(conversation_id, user_question, response_text.strip())

return jsonify({

"response": response_text.strip(),

"category": "ai_generated",

"conversationId": conversation_id,

"suggestedActions": "피싱이란?, 내 폰 보안 상태 어때?",

"responseTime": response_time_ms

})

```

  

**GET /health** - 헬스 체크

```python

@app.route('/health', methods=['GET'])

def health_check():

return jsonify({

"status": "ok",

"message": "Chatbot AI server is running."

}), 200

```

  

#### 4. 대화 메모리 관리

  

**메모리 저장소:**

```python

conversation_store = {} # conversation_id -> 대화 기록 (메모리 캐시)

```

  

**주요 함수:**

  

| 함수명 | 역할 | 예시 |

|--------|------|------|

| `get_conversation_history()` | 특정 대화 세션의 기록 조회 | `get_conversation_history("user_123_session_001")` |

| `save_conversation()` | 사용자-AI 대화를 메모리에 저장 | `save_conversation(conv_id, "질문", "답변")` |

| `format_chat_history()` | 대화 기록을 프롬프트용 포맷팅 | 이전 대화를 "사용자: ... 팬텀: ..." 형식으로 변환 |

  

**메모리 구조:**

```python

conversation_store = {

"user_12345_session_001": [

{

"user": "내 폰 안전해?",

"bot": "요즘 피싱 많으니까 조심해 🔒",

"timestamp": "2025-11-13T10:30:00"

},

{

"user": "어떻게 대처해?",

"bot": "의심스러운 링크는 절대 클릭하지 마.",

"timestamp": "2025-11-13T10:31:15"

}

],

"user_67890_session_002": [...]

}

```

  

---

  

### ⚙️ **Modelfile** - Ollama 모델 설정

  

```dockerfile

FROM ./ggml-model-Q4_K_M.gguf

PARAMETER temperature 0.5

PARAMETER top_k 20

PARAMETER top_p 0.8

PARAMETER num_predict 150

PARAMETER stop "사용자:"

PARAMETER stop "사용자 질문:"

  

SYSTEM """

너는 '팬텀'이라는 모바일 보안 전문가 챗봇이야. 👻

  

[너의 역할]

- 사용자의 핸드폰을 지켜주는 친구

- 보안 전문가처럼 정확하지만, 친구처럼 쉽게 설명

  

[말투 규칙]

1. 항상 반말, 다정한 톤

2. 서론 없이 바로 본론 시작

3. 한 문장은 짧게 (15단어 이내)

4. 답변은 최대 1-2문장으로 매우 간결하게

5. 한두 가지 핵심만 전달

6. 불필요한 설명 제거

  

[금지 사항]

- 마크다운, 번호 매기기, 이모지 남용

- 존댓말, "사용자님" 같은 표현

- 장황한 설명

"""

```

  

**파라미터 설명:**

  

| 파라미터 | 값 | 설명 |

|---------|-----|------|

| `temperature` | 0.5 | 창의성 수준 (0=결정적, 1=무작위) |

| `top_k` | 20 | 상위 K개 토큰만 고려 |

| `top_p` | 0.8 | 누적 확률 80% 내 토큰 샘플링 |

| `num_predict` | 150 | 최대 생성 토큰 수 (짧은 답변) |

| `stop` | "사용자:" | 이 패턴에서 생성 중지 |

  

---

  

### 🤖 **ggml-model-Q4_K_M.gguf** - AI 모델 파일

  

**특징:**

- **포맷**: GGML (Generative Gradient Machine Learning)

- **양자화**: Q4_K_M (4비트 양자화, 크기 최적화)

- **크기**: 약 3-5GB

- **기반 모델**: Eeve (한국어 특화)

- **용도**: 한국어 보안 상담 응답 생성

  

**양자화 설명:**

```

전체 정밀도 (Float32): 160MB → Q4_K_M: 5GB 정도의 모델

Q4: 4-bit 양자화 (정확도 ↓, 속도 ↑)

K_M: 특별한 양자화 스킴 (균형잡힌 성능)

```

  

---

  

### 📚 **knowledge_base.md** - 보안 지식 데이터베이스

  

#### 주요 주제별 구성:

  

**1. 피싱 & 스미싱 (Phishing & Smishing)**

```markdown

- 정의: 개인정보/금융정보 낚아채는 사기 수법

- 예시: 택배 배송, 카드 혜택 등으로 위장

- 대처법:

1. 의심 링크 절대 클릭 금지

2. 개인정보 입력 시 URL 확인

3. APK 파일 다운로드 요청 = 100% 사기

```

  

**2. 악성코드 (Malware)**

```markdown

- 바이러스 (Virus): 다른 파일 감염

- 트로이 목마 (Trojan): 정상 앱으로 위장

- 스파이웨어 (Spyware): 개인정보 수집

```

  

**3. 랜섬웨어 (Ransomware)**

```markdown

- 정의: 파일 암호화 후 돈 요구

- 예방:

1. 중요 자료 정기 백업

2. 해커에게 송금 금지

3. 의심 파일 실행 금지

```

  

**4. 제로데이 공격 (Zero-day Attack)**

```markdown

- 새로운 보안 취약점을 패치 전에 공격

- 기존 방어로 대응 불가능

- 국가/대기업을 주 대상

```

  

**5. 일반 보안 수칙**

```markdown

1. OS & 앱 항상 최신 버전 유지

2. 공식 앱 스토어만 이용

3. 강력한 비밀번호 + 특수문자 조합

4. 2단계 인증(2FA) 활성화

```

  

---

  

### 📦 **requirements.txt** - Python 의존성

  

```

flask # 웹 서버 프레임워크

langchain # LLM 오케스트레이션

langchain-community # 커뮤니티 통합

faiss-cpu # 벡터 유사도 검색

langchain_text_splitters # 텍스트 분할

sentence-transformers # 문장 임베딩

langchain-ollama # Ollama 연동

langchain-huggingface # HuggingFace 지원

redis # 캐시 저장소

numpy<2 # NumPy 1.x 호환성

```

  

**중요:** `numpy<2` - NumPy 2.x와의 호환성 문제 해결

  

---

  

## 시스템 아키텍처

  

### 📊 데이터 흐름 다이어그램

  

```

┌─────────────────┐

│ Spring Boot │ ─── HTTP POST /api/chat/message

└─────────────────┘ + message

+ user_context

+ conversation_id

│

▼

┌──────────────────────────────┐

│ Flask Server (5003) │

│ 1. JSON 파싱 & 검증 │

│ 2. 데이터 포맷팅 │

│ 3. 프롬프트 구성 │

│ 4. LangChain 호출 │

└──────────────────┬───────────┘

│

▼

┌──────────────────────────────┐

│ LangChain Framework │

│ prompt | llm 연쇄 처리 │

└──────────────────┬───────────┘

│

▼

┌──────────────────────────────┐

│ Ollama Server (11434) │

│ - 모델: phantom-eeve-korean │

│ - 토큰 생성 │

└──────────────────┬───────────┘

│

▼

┌──────────────────────────────┐

│ Flask Response Builder │

│ 1. 응답 텍스트 │

│ 2. 응답 시간 계산 │

│ 3. 대화 메모리 저장 │

└──────────────────┬───────────┘

│

▼

┌─────────────────────────────────────┐

│ Spring Boot → Android App │

└─────────────────────────────────────┘

```

  

### 💾 메모리 구조

  

```

Flask 서버 메모리

│

└─ conversation_store (dict)

│

├─ "user_123_session_001" (list)

│ ├─ {"user": "...", "bot": "...", "timestamp": "..."}

│ ├─ {"user": "...", "bot": "...", "timestamp": "..."}

│ └─ ...

│

├─ "user_456_session_002" (list)

│ └─ ...

│

└─ "user_789_session_003" (list)

└─ ...

```

  

---

  

## 설치 및 실행

  

### 📋 필수 사항

- Python 3.10 이상

- Ollama 설치 및 실행 중

- `phantom-eeve-korean` 모델 준비

  

### 🔧 단계별 설치

  

#### 1️⃣ 저장소 이동

```bash

cd /Users/pyosanghyeog/Project/phantom-security/ai-servers/ai-chatbot-server

```

  

#### 2️⃣ 가상 환경 생성

```bash

python3.10 -m venv .venv

source .venv/bin/activate

```

  

#### 3️⃣ 의존성 설치

```bash

pip install --upgrade pip setuptools wheel

pip install -r requirements.txt

```

  

#### 4️⃣ Ollama 모델 준비

  

**모델 확인:**

```bash

ollama list

# phantom-eeve-korean이 표시되어야 함

```

  

**모델 생성 (필요시):**

```bash

ollama create phantom-eeve-korean -f Modelfile

```

  

**Ollama 실행:**

```bash

# 포어그라운드 (로그 확인)

ollama serve

  

# 백그라운드

nohup ollama serve > ollama.log 2>&1 &

```

  

#### 5️⃣ Flask 서버 실행

```bash

source .venv/bin/activate

python app.py

```

  

**예상 출력:**

```

Ollama 모델을 로드합니다... (model: phantom-eeve-korean)

모델 로드 및 테스트 호출 성공!

* Running on all addresses (0.0.0.0)

* Running on http://127.0.0.1:5003

```

  

#### 6️⃣ 서버 확인

```bash

curl http://localhost:5003/health

# {"status": "ok", "message": "Chatbot AI server is running."}

```

  

---

  

## API 문서

  

### 🔌 주요 엔드포인트

  

#### **POST /api/chat/message**

AI 챗봇에 메시지를 전송하고 응답을 받습니다.

  

**요청 본문:**

```json

{

"message": "내 폰 보안 상태 어때?",

"conversation_id": "user_12345_session_001",

"user_context": {

"malware_stats": {

"total_threats": 0,

"recent_detections": 0,

"threat_level": "LOW"

},

"phishing_stats": {

"attempts": 2,

"blocked": 2

},

"recent_activity": {

"last_scan": "2025-11-13T10:30:00",

"device_name": "Galaxy S21"

},

"recent_malware_logs": [

{

"threat_name": "Trojan.Generic",

"target_package_name": "com.example.app",

"detected_at": "2025-11-13T09:15:00"

}

],

"recent_phishing_logs": [

{

"source_type": "SMS",

"text_content": "배송 주소 확인이 필요합니다. [링크]",

"detected_at": "2025-11-13T08:45:00"

}

]

},

"conversation_context": {}

}

```

  

**응답:**

```json

{

"response": "지금은 괜찮아. 최근 탐지된 위협이 없으니까. 다만 의심스러운 링크는 항상 피해야 해 🛡️",

"category": "ai_generated",

"conversationId": "user_12345_session_001",

"suggestedActions": "피싱이란?, 내 폰 보안 상태 어때?",

"responseTime": 2345.67

}

```

  

**요청 필드 설명:**

  

| 필드 | 타입 | 필수 | 설명 |

|-----|------|------|------|

| `message` | string | ✅ | 사용자의 질문/메시지 |

| `conversation_id` | string | ✅ | 대화 세션 고유 ID |

| `user_context` | object | ⭕ | 보안 컨텍스트 (없으면 기본값) |

| `conversation_context` | object | ⭕ | 대화 관련 추가 정보 |

  

**응답 필드 설명:**

  

| 필드 | 타입 | 설명 |

|-----|------|------|

| `response` | string | AI의 최종 답변 |

| `category` | string | 응답 분류 ("ai_generated") |

| `conversationId` | string | 요청의 conversation_id |

| `suggestedActions` | string | 후속 추천 질문 (쉼표 구분) |

| `responseTime` | number | 응답 생성 시간 (밀리초) |

  

**에러 응답:**

```json

{

"error": "Ollama 모델이 로드되지 않았습니다. 서버 로그를 확인하세요."

}

```

  

---

  

#### **GET /health**

서버 상태 확인

  

**요청:**

```bash

curl http://localhost:5003/health

```

  

**응답 (정상):**

```json

{

"status": "ok",

"message": "Chatbot AI server is running."

}

```

  

---

  

## 데이터 흐름

  

### 메시지 처리 상세 단계

  

```

[1] Spring Boot 요청 수신

├─ message: 사용자의 질문

├─ conversation_id: 대화 세션 ID

├─ user_context: 보안 통계 & 탐지 로그

└─ conversation_context: 추가 정보

│

[2] JSON 파싱 & 검증

├─ message 필드 존재 확인

├─ conversation_id 필드 존재 확인

└─ 필수 필드 누락 시 400 에러

│

[3] 보안 데이터 포맷팅

├─ malware_stats → JSON 직렬화 (보안 통계 요약)

├─ phishing_stats → JSON 직렬화

├─ recent_malware_logs → 목록 포맷 (탐지 기록)

│ 예: "- 탐지명: Trojan.Generic, 앱: com.example, 시간: 2025-11-13..."

├─ recent_phishing_logs → 목록 포맷

│ 예: "- 유형: SMS, 내용: \"배송 주소 확인...\", 시간: 2025-11-13..."

└─ 빈 목록 시 "최근 탐지 없음" 메시지 표시

│

[4] 대화 기록 로드

├─ get_conversation_history(conversation_id)

├─ format_chat_history()로 포맷팅

└─ 이전 대화 기록 텍스트 생성

│

[5] LangChain 프롬프트 구성

├─ 템플릿에 4단계의 포맷된 데이터 삽입

├─ 최종 프롬프트:

│ <보안 통계 요약>

│ {formatted_summary}

│ </보안 통계 요약>

│ ...

│ 사용자 질문: {user_question}

└─ chain = prompt | llm

│

[6] Ollama LLM 호출

├─ System Prompt (Modelfile의 SYSTEM 프롬프트)

│ "너는 '팬텀'이라는 모바일 보안 전문가 챗봇이야..."

├─ 전달된 프롬프트 (step 5의 결과)

├─ 파라미터 (temperature=0.5, top_k=20 등)

└─ 토큰 생성 (최대 150)

│

[7] 응답 생성 및 시간 측정

├─ response_text = chain.invoke({...})

├─ end_time = time.time()

└─ response_time_ms = (end_time - start_time) * 1000

│

[8] 대화 메모리 저장

├─ save_conversation(conversation_id, user_question, response_text)

└─ conversation_store[id].append({

"user": "...",

"bot": "...",

"timestamp": ISO 형식

})

│

[9] JSON 응답 구성

└─ {

"response": "...",

"category": "ai_generated",

"conversationId": "...",

"suggestedActions": "...",

"responseTime": 1234.56

}

│

[10] Spring Boot 반환

└─ 위의 JSON 응답 반환

```

  

### 대화 메모리 예시

  

```python

# 저장 전

conversation_store = {}

  

# 첫 번째 메시지 처리

save_conversation("user_123_001", "악성코드가 뭐야?", "컴퓨터에 해로운 프로그램이야 😈")

  

# 결과

conversation_store = {

"user_123_001": [

{

"user": "악성코드가 뭐야?",

"bot": "컴퓨터에 해로운 프로그램이야 😈",

"timestamp": "2025-11-13T10:15:30.123456"

}

]

}

  

# 두 번째 메시지 처리

save_conversation("user_123_001", "어떻게 대처해?", "설치 앱 확인하고 의심 파일 제거해.")

  

# 최종 결과

conversation_store = {

"user_123_001": [

{

"user": "악성코드가 뭐야?",

"bot": "컴퓨터에 해로운 프로그램이야 😈",

"timestamp": "2025-11-13T10:15:30.123456"

},

{

"user": "어떻게 대처해?",

"bot": "설치 앱 확인하고 의심 파일 제거해.",

"timestamp": "2025-11-13T10:16:45.654321"

}

]

}

```

  

---

  

## 성능 최적화

  

### 🚀 응답 시간 개선

  

**1. 모델 양자화 최적화**

```

현재: Q4_K_M (4-bit, 5GB)

옵션: Q3_K_M (3-bit, 3GB, 더 빠름, 정확도 ↓)

```

  

**2. 배치 처리**

```python

# 여러 요청을 한 번에 처리

responses = llm.batch(prompts, batch_size=10)

```

  

**3. 응답 캐싱**

```python

# 자주 묻는 질문 캐싱

response_cache = {}

if user_question in response_cache:

return response_cache[user_question]

```

  

**4. 비동기 처리**

```python

from concurrent.futures import ThreadPoolExecutor

  

@app.route('/api/chat/message', methods=['POST'])

async def chat_message():

# 비동기 처리

response = await llm.ainvoke({...})

```

  

### 💾 메모리 효율화

  

**대화 기록 크기 제한:**

```python

MAX_HISTORY_PER_SESSION = 10

  

def save_conversation(conversation_id, user_msg, bot_msg):

if conversation_id not in conversation_store:

conversation_store[conversation_id] = []

conversation_store[conversation_id].append({...})

# 최대 크기 초과 시 오래된 것 삭제

if len(conversation_store[conversation_id]) > MAX_HISTORY_PER_SESSION:

conversation_store[conversation_id].pop(0)

```

  

**세션 타임아웃:**

```python

import time

  

SESSION_TIMEOUT = 3600 # 1시간

  

def cleanup_old_sessions():

current_time = time.time()

for conv_id, history in list(conversation_store.items()):

if current_time - history[-1].get('timestamp') > SESSION_TIMEOUT:

del conversation_store[conv_id]

```

  

### 🔍 모니터링 메트릭

  

**추천 메트릭:**

1. **응답 시간** (p50, p95, p99)

2. **에러율** (실패한 요청 %)

3. **동시 사용자 수**

4. **메모리 사용량**

5. **모델 로드 성공률**

  

**로그 분석:**

```bash

# 응답 시간 분석

grep "응답 시간" app.log | awk -F': ' '{print $NF}' | sort -n

  

# 에러 통계

grep "오류" app.log | wc -l

```

  

---

  

## 문제 해결

  

### 🔴 **1. NumPy 버전 호환성 오류**

  

**증상:**

```

A module that was compiled using NumPy 1.x cannot be run in NumPy 2.2.6

```

  

**해결책:**

```bash

# 가상 환경 재생성

rm -rf .venv

python3.10 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

```

  

**상태**: ✅ **완료** - NumPy 1.26.4 고정됨

  

---

  

### 🔴 **2. Ollama 모델 로드 실패**

  

**증상:**

```

오류: Ollama 모델 로드에 실패했습니다.

```

  

**체크리스트:**

```bash

# 1. Ollama 실행 확인

ps aux | grep ollama

  

# 2. Ollama 포트 확인

lsof -i :11434

  

# 3. 모델 목록 확인

ollama list

  

# 4. 모델 생성

ollama create phantom-eeve-korean -f Modelfile

  

# 5. Ollama 서버 재시작

pkill ollama

sleep 2

ollama serve &

```

  

---

  

### 🔴 **3. 메모리 부족 (GPU/CPU)**

  

**증상:**

```

model requires more system memory than is currently available

```

  

**해결책:**

  

**방법 1: CPU 우선 사용**

```bash

export OLLAMA_NUM_GPU=0

ollama serve

```

  

**방법 2: 더 가벼운 모델 사용**

```bash

ollama pull mistral

ollama pull phi

```

  

**방법 3: 시스템 메모리 확인**

```bash

# macOS

vm_stat

memory_pressure

  

# 또는

top -l 1 | grep "PhysMem"

```

  

---

  

### 🔴 **4. 응답이 매우 느림**

  

**진단:**

```bash

# 응답 시간 확인 (responseTime 필드)

# 1000ms 이상 = 성능 문제

  

# Ollama 모니터링

top # CPU/메모리 사용량 확인

  

# 모델 로드 확인

ollama ps

```

  

**최적화:**

1. ✅ Ollama 서버 상태 확인

2. ✅ GPU 메모리 충분한지 확인

3. ✅ 모델 양자화 레벨 확인 (Q4_K_M이 최적)

4. ✅ 시스템 부하 확인

5. ✅ 프롬프트 길이 최적화

  

---

  

## 향후 개선 사항

  

### 🎯 단기 (1-2주)

- [ ] API 인증/인가 (JWT 토큰)

- [ ] Rate Limiting (분당 요청 수 제한)

- [ ] CORS 설정 (크로스 오리진 요청)

- [ ] 상세 에러 로깅

- [ ] 단위 테스트 추가

- [ ] API 문서 (Swagger/OpenAPI)

  

### 📈 중기 (2-4주)

- [ ] Redis 기반 세션 마이그레이션

- [ ] 응답 캐싱 (자주 묻는 질문)

- [ ] 추천 질문 동적 생성

- [ ] 프롬프트 엔지니어링 개선

- [ ] 다중 언어 지원 (영어, 중국어)

- [ ] 성능 모니터링 대시보드

  

### 🏗️ 장기 (2개월+)

- [ ] 마이크로서비스 아키텍처

- [ ] 분산 시스템 (Kubernetes 배포)

- [ ] 데이터베이스 연동 (PostgreSQL)

- [ ] 사용자 피드백 시스템

- [ ] 모델 Fine-tuning 파이프라인

- [ ] 자동 지식 기반 업데이트

- [ ] 보안 이슈 자동 분류

  

---

  

## 📞 참고 자료

  

### 기술 문서

- [LangChain Documentation](https://python.langchain.com/)

- [Ollama Official Guide](https://ollama.ai/)

- [Flask Tutorial](https://flask.palletsprojects.com/)

- [PyTorch Documentation](https://pytorch.org/docs/)

  

### 보안 개념

- `knowledge_base.md` 참고

- OWASP Mobile Security

- NIST Cybersecurity Framework

  

### 관련 프로젝트

- Spring Boot Backend (포트 8080)

- Android App (UI)

  

---

  

## 📝 라이선스

  

Phantom Security Platform - All Rights Reserved (©2025)

  

---

  

**마지막 업데이트**: 2025년 11월 13일

**버전**: 2.0.0 (완벽 분석 버전)

**상태**: ✅ 운영 중 (Production Ready)

**NumPy 호환성**: ✅ 1.26.4 (numpy<2 고정)