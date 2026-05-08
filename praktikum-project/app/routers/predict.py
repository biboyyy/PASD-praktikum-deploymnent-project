from fastapi import APIRouter, HTTPException
from app.schemas.prediction import (
    ReviewInput, PredictionOutput,
    BatchReviewInput, BatchPredictionOutput
)
from app.services.prediction_service import predict_single, predict_batch

router = APIRouter()


@router.post("/predict", response_model=PredictionOutput, summary="Prediksi satu review")
async def predict(review: ReviewInput):
    """
    Analisis sentimen satu teks review.

    - **text**: teks ulasan (3–1000 karakter)
    - **product_id**: ID produk opsional untuk tracking
    """
    try:
        return predict_single(review)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {e}")


@router.post(
    "/predict/batch",
    response_model=BatchPredictionOutput,
    summary="Prediksi banyak review sekaligus"
)
async def predict_batch_endpoint(batch: BatchReviewInput):
    """
    Analisis sentimen hingga **50 review** dalam satu request.
    Response mencakup ringkasan jumlah positif/negatif.
    """
    try:
        return predict_batch(batch.reviews)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch prediction error: {e}")
