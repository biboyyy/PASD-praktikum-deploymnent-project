from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import predict, health
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

app = FastAPI(
    title="Sentiment Analysis API",
    description="API untuk analisis sentimen review produk — Praktikum PASD",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["Health"])
app.include_router(predict.router, prefix="/api/v1", tags=["Prediction"])

@app.on_event("startup")
async def startup_event():
    logger.info("🚀 Sentiment Analysis API started successfully")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
