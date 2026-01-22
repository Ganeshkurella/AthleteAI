from fastapi import FastAPI

app = FastAPI(title="AthleteAI MVP")

@app.get("/")
def root():
    return {"status": "AthleteAI backend running"}
