from fastapi import FastAPI
from app.schemas import CompareRequest
from app.compare import compare_options

app = FastAPI(title="Trade-Off AI")

@app.post("/compare")
def compare(request: CompareRequest):
    return compare_options(request)
