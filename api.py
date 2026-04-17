from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import creer_agent

app = FastAPI(title="Agent Financier API")

agent = creer_agent()


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    response: str

@app.post("/api/agent/query", response_model=QueryResponse)
async def ask_agent(request: QueryRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="La question ne peut pas être vide.")
    try:
        result = agent.invoke({"input": request.query})
        return QueryResponse(response=result["output"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


