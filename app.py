from fastapi import FastAPI
from retriever import HybridRetriever

app = FastAPI()
retriever = HybridRetriever()

@app.post("/ask")
async def ask_ai(prompt: str):
    # 검색 수행
    results = retriever.search(prompt)
    
    # 공모전 규격에 맞춰 응답
    return {
        "response": f"검색된 관련 문서 ID: {', '.join(results)}",
        "inference_result": results
    }