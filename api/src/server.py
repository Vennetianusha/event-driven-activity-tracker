from fastapi import FastAPI
from src.routes.activity_routes import router as activity_router
from src.middlewares.rate_limiter import rate_limiter
from starlette.middleware.base import BaseHTTPMiddleware

app = FastAPI()

# add middleware
app.add_middleware(BaseHTTPMiddleware, dispatch=rate_limiter)


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(activity_router, prefix="/api/v1")