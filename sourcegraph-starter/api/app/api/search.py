from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
import requests

router = APIRouter()

class SemanticQuery(BaseModel):
    q: str
    k: int = 10

VECTOR_URL = "http://vectorstore:5100/query"

@router.post('/semantic')
async def semantic_search(payload: SemanticQuery):
    r = requests.post(VECTOR_URL, json={"query": payload.q, "k": payload.k})
    if r.status_code != 200:
        raise HTTPException(status_code=500, detail="vector query failed")
    return r.json()

@router.get('/keyword')
async def keyword_search(q: str = Query(..., min_length=1)):
    import subprocess
    cmd = ["rg", "-n", "--hidden", q, "/repos"]  # ripgrep required in container
    p = subprocess.run(cmd, capture_output=True, text=True)
    lines = p.stdout.splitlines()
    results = []
    for ln in lines[:100]:
        parts = ln.split(':', 1)
        if len(parts) == 2:
            path, rest = parts
        else:
            path = parts[0]; rest = ''
        results.append({"path": path, "preview": rest[:300]})
    return {"hits": results}
