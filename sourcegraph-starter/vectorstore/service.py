from flask import Flask, request, jsonify
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

app = Flask('vectorstore')
model = SentenceTransformer('all-MiniLM-L6-v2')
index = None
metas = []

@app.route('/init', methods=['POST'])
def init_index():
    global index, metas
    dim = 384
    index = faiss.IndexFlatL2(dim)
    metas = []
    return jsonify({"ok": True})

@app.route('/upsert', methods=['POST'])
def upsert():
    global index, metas
    docs = request.json.get('docs', [])
    texts = [d['text'] for d in docs]
    emb = model.encode(texts)
    index.add(emb)
    metas.extend(docs)
    return jsonify({"added": len(docs)})

@app.route('/query', methods=['POST'])
def query():
    q = request.json.get('query')
    k = int(request.json.get('k', 10))
    vec = model.encode([q])
    D, I = index.search(vec, k)
    out = []
    for i,dist in zip(I[0], D[0]):
        if i < len(metas):
            m = metas[i].copy()
            m['score'] = float(dist)
            out.append(m)
    return jsonify({"results": out})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5100)
