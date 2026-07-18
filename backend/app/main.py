from fastapi import FastAPI

app = FastAPI(
    title="AI-Based Insider Threat Detection System",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Backend is running successfully!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }