from fastapi import FastAPI

app = FastAPI(
    tittle="Ai-Recruitment copilot API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "welcome to Ai Recruitment Copilot API"
    }