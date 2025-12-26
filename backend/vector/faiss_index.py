import faiss
import numpy as np

DIM = 768

index = faiss.IndexFlatIP(DIM)
job_id_map = []

def add_job_embedding(job_id, vector):
    vector = np.array(vector, dtype="float32").reshape(1, -1)
    index.add(vector)
    job_id_map.append(job_id)

def search_similar(vector, top_k=5):
    if index.ntotal == 0:
        return []

    vector = np.array(vector, dtype="float32").reshape(1, -1)
    scores, indices = index.search(vector, top_k)

    results = []
    for i, idx in enumerate(indices[0]):
        if idx < len(job_id_map):
            results.append((job_id_map[idx], float(scores[0][i])))

    return results
