from fastapi import FastAPI

app = FastAPI(title="Applied AI Engineering Lab")

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Applied AI Engineering Lab",}
