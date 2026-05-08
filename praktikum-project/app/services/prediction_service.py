from app.models.sentiment_model import get_model
from app.schemas.prediction import (
    ReviewInput, PredictionOutput,
    BatchPredictionOutput
)


def predict_single(review: ReviewInput) -> PredictionOutput:
    """Prediksi sentimen satu ulasan."""
    model = get_model()
    result = model.predict(review.text)
    return PredictionOutput(
        text=review.text,
        product_id=review.product_id,
        **result
    )


def predict_batch(reviews: list[ReviewInput]) -> BatchPredictionOutput:
    """Prediksi sentimen banyak ulasan sekaligus."""
    results = [predict_single(r) for r in reviews]
    pos = sum(1 for r in results if r.label == 1)
    neg = len(results) - pos
    return BatchPredictionOutput(
        results=results,
        total=len(results),
        positive_count=pos,
        negative_count=neg
    )
