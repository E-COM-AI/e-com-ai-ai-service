from fastapi import FastAPI
from pydantic import BaseModel

# FastAPI 앱 생성
# 역할: 전체 API 서버의 시작점 (Spring Boot의 @SpringBootApplication 같은 역할)
app = FastAPI()

# -----------------------------
# 1. Health Check API
# -----------------------------
# 역할:
# - 서버가 살아있는지 확인
# - Docker / Kubernetes / Spring gateway에서 헬스체크 용도로 사용
@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }

# -----------------------------
# 2. Request DTO (Pydantic)
# -----------------------------
# 역할:
# - /predict API로 들어오는 요청 구조 정의
# - Spring의 DTO와 동일한 역할
class PredictRequest(BaseModel):
    text: str  # AI 분석할 입력 텍스트

# -----------------------------
# 3. Predict API (AI 진입점)
# -----------------------------
# 역할:
# - 실제 AI 모델 호출 자리
# - 지금은 더미 응답 → 이후 LLM / ML 모델 연결
@app.post("/predict")
def predict(request: PredictRequest):
    
    # -------------------------
    # AI 처리 영역 (현재는 mock)
    # -------------------------
    input_text = request.text

    # TODO: 실제 모델 연결 위치
    result = f"[AI RESULT] processed: {input_text}"

    return {
        "input": input_text,
        "result": result
    }