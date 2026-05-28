# 🔍 Track 2: Hybrid AI Retriever (하이브리드 AI 검색 서비스)

> **공모전 출품용 RAG(Retrieval-Augmented Generation) 기반 하이브리드 검색 API 서비스**  
> 사용자의 질의(Prompt)를 분석하여 가장 관련성 높은 문서를 빠르고 정확하게 찾아주는 검색(Retriever) 백엔드 애플리케이션입니다. 

---

## 💡 프로젝트 소개 (About the Project)

**Track 2** 프로젝트는 대용량 문서 환경에서 사용자의 질문에 알맞은 답변의 근거 자료를 찾아내는 검색 엔진 모듈입니다. 일반적인 키워드 검색의 한계를 넘기 위해 **의미 기반의 Dense Search(FAISS)**와 **키워드 기반의 Sparse Search(BM25)**를 결합한 **하이브리드 검색 시스템**을 구축했습니다.

두 가지 검색 결과를 **RRF (Reciprocal Rank Fusion)** 알고리즘으로 재정렬(Re-ranking)하여, 정확도(Precision)와 재현율(Recall)을 모두 극대화한 것이 특징입니다. API는 FastAPI로 구현되어 있으며, 빠르고 가벼운 Docker 컨테이너 환경에서 배포될 수 있도록 최적화되었습니다.

---

## 🌟 주요 기능 및 로직 (Key Features)

### 1. ⚡ FastAPI 기반 고속 API 제공 (`app.py`)
- `POST /ask` 엔드포인트를 통해 사용자 질의(Prompt) 접수
- 공모전 규격에 맞춘 명확한 JSON 형태의 응답(`inference_result`) 반환

### 2. 🧠 하이브리드 검색 시스템 (`retriever.py`)
- **Dense Search (의미 검색):** `SentenceTransformer` 모델을 사용하여 질의를 벡터로 변환하고, `FAISS` 인덱스를 통해 문맥적 의미가 유사한 문서를 고속 탐색
- **Sparse Search (키워드 검색):** `BM25` 알고리즘을 활용하여 특정 고유 명사나 핵심 키워드가 포함된 문서를 정확하게 매칭

### 3. ⚖️ RRF (Reciprocal Rank Fusion) 재정렬
- Dense Search와 Sparse Search의 결과를 합산하기 위해, 각 검색 결과의 순위(Rank)를 점수로 환산하여 최종 가중치 합산(Score)
- 한쪽 모델에 치우치지 않고 가장 신뢰도 높은 최적의 Top-K 문서 ID 반환

---

## 🛠 기술 스택 (Tech Stack)

### **Backend Framework**
- **FastAPI / Uvicorn**: 비동기 처리를 지원하는 빠르고 직관적인 Python 웹 프레임워크

### **AI & Machine Learning**
- **Sentence-Transformers**: 텍스트 임베딩 모델 (Dense Vector 추출)
- **FAISS (faiss-cpu)**: 메타(Meta)에서 개발한 고속 유사도 검색 및 밀집 벡터 클러스터링 라이브러리
- **Rank-BM25**: 텍스트 기반 키워드 검색 알고리즘 구현체

### **Infra & Deployment**
- **Docker**: `python:3.10-slim` 기반 환경. FAISS 실행에 필요한 `libgomp1` 의존성만 최소한으로 설치하여 경량화된 이미지 제공

---

## 📂 프로젝트 구조 (Project Structure)

```text
track2/
├── app.py                 # FastAPI 앱 엔드포인트 및 라우팅
├── retriever.py           # 하이브리드 검색 엔진 (FAISS + BM25 + RRF)
├── test.py                # 모듈 테스트 스크립트
├── requirements.txt       # 의존성 패키지 목록
├── Dockerfile             # 컨테이너화 및 배포 설정
├── data/                  # FAISS 인덱스(.bin), BM25 모델(.pkl), 매핑 데이터(.json)
├── models/                # 로컬에 다운로드된 SentenceTransformer 임베딩 모델
├── index/                 # (추가 데이터 및 인덱스 백업)
├── src/                   # 보조 소스코드 디렉토리
└── venv/                  # Python 가상 환경
```

---

## 🚀 설치 및 실행 방법 (Getting Started)

### 1. 로컬 환경에서 직접 실행하기
```bash
# 1. 의존성 설치
pip install -r requirements.txt

# 2. FastAPI 서버 실행
uvicorn app:app --host 0.0.0.0 --port 3000
```

### 2. Docker를 이용한 배포 (Recommended)
```bash
# 1. 도커 이미지 빌드
docker build -t track2-retriever .

# 2. 도커 컨테이너 실행
docker run -d -p 3000:3000 track2-retriever
```

### 3. API 테스트
서버 실행 후, 아래와 같이 API를 호출하여 검색 결과를 테스트할 수 있습니다.
```bash
curl -X POST "http://localhost:3000/ask?prompt=검색하고_싶은_내용"
```
**응답 예시:**
```json
{
  "response": "검색된 관련 문서 ID: doc_101, doc_42, doc_55",
  "inference_result": ["doc_101", "doc_42", "doc_55"]
}
```

---

## 📈 프로젝트 성과 및 배운 점
- 의미 기반 검색과 키워드 기반 검색의 장단점을 파악하고, 이를 결합하여 검색 정확도를 높이는 RRF 로직을 직접 구현해 볼 수 있었습니다.
- In-memory 기반의 FAISS 인덱스 로드와 피클링된 BM25 모델을 사용하여 빠른 응답 속도를 달성했습니다.
- Dockerizing 과정에서 `faiss-cpu` 구동 시 발생하는 C++ 라이브러리 의존성(`libgomp1`) 문제를 해결하며 컨테이너 환경에 대한 이해도를 높였습니다.

---

> 이 프로젝트는 개발 및 AI 모델 활용 능력을 보여주기 위해 작성된 포트폴리오용 자료입니다.
