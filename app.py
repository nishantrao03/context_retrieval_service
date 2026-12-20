
from fastapi import FastAPI
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from core.rate_limiter import limiter
from slowapi.middleware import SlowAPIMiddleware

from routes.ingestion_routes import router as ingestion_router
from routes.update_route import router as update_router
from routes.retrieval_route import router as retrieval_router
from routes.delete_route import router as delete_router
from routes.faq_route import router as faq_router

app = FastAPI(title="Context Retrieval Service")

# Configure rate limiting
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

# Register application routes
app.include_router(ingestion_router)
app.include_router(update_router)
app.include_router(retrieval_router)
app.include_router(delete_router)
app.include_router(faq_router)

app.add_middleware(SlowAPIMiddleware)


@app.get("/health")
def health_check():
    """
    Basic health check endpoint to verify the API is running.
    """
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
