from fastapi import FastAPI
from classifier import similarity
from pydantic import BaseModel

app = FastAPI()

@app.get("/ping")
def check_ping():
    print("Ping received")
    return {"message": "Filter-Engine running fine!"}

class SimilarityRequest(BaseModel):
    data: str
    rule: str
#http://127.0.0.1:8000/should_block
@app.post("/should_block")
def should_block(req: SimilarityRequest):
    print(req.data, req.rule)
    if similarity(req.data, req.rule) > 0.5:
        return "hide"
    else:
        return "show"

#http://127.0.0.1:8000/should_recommend
@app.post("/should_recommend")
def should_recommend(req: SimilarityRequest):
    print(req.data, req.rule)
    if similarity(req.data, req.rule) > 0.5:
        return "recommend"
    else:
        return "do not recommend"