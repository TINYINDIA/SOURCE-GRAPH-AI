import os
import requests
from sentence_transformers import SentenceTransformer

VECTOR_URL = 'http://vectorstore:5100/upsert'
model = SentenceTransformer('all-MiniLM-L6-v2')

ROOT = '/repos'

batch = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    for fn in filenames:
        if fn.endswith(('.py', '.js', '.java', '.go', '.ts', '.c', '.cpp')):
            path = os.path.join(dirpath, fn)
            try:
                with open(path, 'r', errors='ignore') as f:
                    text = f.read()
            except Exception:
                continue
            snippet = text[:6000]
            batch.append({"text": snippet, "path": path})
            if len(batch) >= 64:
                requests.post(VECTOR_URL, json={"docs": batch})
                batch = []
if batch:
    requests.post(VECTOR_URL, json={"docs": batch})
