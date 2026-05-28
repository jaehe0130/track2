FROM python:3.10-slim

WORKDIR /app

# FAISS 실행에 꼭 필요한 라이브러리만 설치 (gcc는 이제 필요 없음!)
RUN apt-get update && apt-get install -y \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 3000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "3000"]