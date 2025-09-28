from fastapi import FastAPI
from app.api import search

app = FastAPI(title="SG Starter API")
app.include_router(search.router, prefix="/api/search")

@app.get('/')
def root():
    return {"msg": "SourceGraph-like Starter API"}
