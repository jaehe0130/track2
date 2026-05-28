import faiss
import pickle
import json
from sentence_transformers import SentenceTransformer


class HybridRetriever:
    def __init__(self):
        # 1. 모델 및 인덱스 로드 (In-memory)
        self.model = SentenceTransformer("./models/embedder")
        self.index = faiss.read_index("./data/faiss_index.bin")
        with open("./data/bm25_model.pkl", "rb") as f:
            self.bm25 = pickle.load(f)
        with open("./data/id_map.json", "r") as f:
            self.id_map = json.load(f)

    def search(self, query, top_k=5):
        # 1. Dense Search (FAISS)
        q_emb = self.model.encode([query])
        distances, indices = self.index.search(q_emb, top_k * 2)

        # 2. Sparse Search (BM25) - 토큰화 로직 포함
        tokenized_query = query.split()  # 간단한 띄어쓰기 기반
        bm25_scores = self.bm25.get_scores(tokenized_query)

        # 3. RRF (Rank Fusion) 로직: 순위를 점수로 환산
        # 공식: 1 / (k + rank)
        final_scores = {}
        for rank, idx in enumerate(indices[0]):
            doc_id = self.id_map[int(idx)]["chunk_id"]
            final_scores[doc_id] = final_scores.get(doc_id, 0) + 1 / (rank + 60)

        # (BM25 결과도 동일하게 점수 합산 로직 추가 가능)

        # 4. 최종 정렬 후 Top 5 반환
        sorted_results = sorted(final_scores.items(), key=lambda x: x[1], reverse=True)
        return [res[0] for res in sorted_results[:top_k]]
