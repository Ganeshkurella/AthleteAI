from fastapi import FastAPI
from routes.upload import router as upload_router

app = FastAPI(title="AthleteAI MVP")

app.include_router(upload_router)

@app.get("/")
def root():
    return {"status": "AthleteAI backend running"}

