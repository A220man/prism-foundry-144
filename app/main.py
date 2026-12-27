from fastapi import FastAPI

app = FastAPI(
    title="prism-foundry-144",
    description="AI/ML developer tools portfolio",
    version="0.1.0",
)


@app.get("/health", tags=["health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "service": "prism-foundry-144"}
