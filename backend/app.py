from fastapi import FastAPI, Request, HTTPException
import httpx
import os

app = FastAPI()

AI_URL = os.getenv('AI_URL', 'http://moltai:5001')

@app.get('/healthz')
async def health():
    return {'status': 'ok'}

@app.post('/predict')
async def predict(request: Request):
    payload = await request.json()
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.post(f'{AI_URL}/predict', json=payload, timeout=5)
            resp.raise_for_status()
        except Exception as e:
            raise HTTPException(status_code=502, detail=str(e))
    return resp.json()
