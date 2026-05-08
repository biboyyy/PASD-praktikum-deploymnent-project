from pydantic import BaseModel, Field
from typing import Optional, List


class ReviewInput(BaseModel):
    text: str = Field(..., min_length=3, max_length=1000,
                      description="Teks review yang akan dianalisis")
    product_id: Optional[str] = Field(None, description="ID produk (opsional)")

    class Config:
        json_schema_extra = {
            "example": {
                "text": "Produk ini sangat bagus dan pengiriman cepat!",
                "product_id": "PROD-001"
            }
        }


class PredictionOutput(BaseModel):
    text: str
    sentiment: str          # "positif" | "negatif"
    confidence: float       # 0.0 – 1.0
    label: int              # 1 = positif, 0 = negatif
    product_id: Optional[str] = None


class BatchReviewInput(BaseModel):
    reviews: List[ReviewInput] = Field(..., max_length=50,
                                        description="Maksimal 50 review per request")


class BatchPredictionOutput(BaseModel):
    results: List[PredictionOutput]
    total: int
    positive_count: int
    negative_count: int
