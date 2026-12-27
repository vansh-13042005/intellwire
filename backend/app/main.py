"""Entry point for the IntelliWire API."""

from fastapi import FastAPI

APP_NAME = "IntelliWire API"
APP_VERSION = "1.0.0"

app = FastAPI(
    title=APP_NAME,
    description="Backend API for IntelliWire, an AI-powered global news and intelligence dashboard.",
    version=APP_VERSION,
)


@app.get("/")
def read_root() -> dict[str, str]:
    """Return basic information about the API."""
    return {
        "application": APP_NAME,
        "status": "running",
        "version": APP_VERSION,
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Report that the application process is able to respond."""
    return {"status": "healthy"}