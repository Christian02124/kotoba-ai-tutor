from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Kotoba AI Tutor API running"}