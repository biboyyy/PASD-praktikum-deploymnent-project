import pickle
import os
from pydoc import text
import numpy as np
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

# Kata kunci untuk fallback rule-based (bahasa Indonesia)
POSITIVE_WORDS = [
    "bagus", "baik", "suka", "senang", "mantap", "keren", "enak",
    "recommended", "puas", "cepat", "oke", "memuaskan", "berkualitas",
    "terbaik", "nyaman", "ramah", "responsif", "original", "sesuai"
]
NEGATIVE_WORDS = [
    "jelek", "buruk", "kecewa", "lambat", "rusak", "boros", "mahal",
    "tidak", "gagal", "payah", "zonk", "palsu", "mengecewakan",
    "lama", "rewel", "berat", "kasar", "salah", "bohong", "tipu"
]


class SentimentModel:
    """Wrapper model sentimen. Prioritas: model pkl → rule-based fallback."""

    def __init__(self):
        self.model = None
        self.vectorizer = None
        self._load_model()

    def _load_model(self):
        model_path = os.getenv("MODEL_PATH", "models/sentiment_model.pkl")
        vectorizer_path = os.getenv("VECTORIZER_PATH", "models/vectorizer.pkl")
        try:
            with open(model_path, "rb") as f:
                self.model = pickle.load(f)
            with open(vectorizer_path, "rb") as f:
                self.vectorizer = pickle.load(f)
            logger.info("✅ ML model loaded from disk")
        except FileNotFoundError:
            logger.warning("⚠️  Model PKL tidak ditemukan — menggunakan rule-based fallback")

    def predict(self, text: str) -> dict:
        if self.model and self.vectorizer:
            X = self.vectorizer.transform([text])
            label = int(self.model.predict(X)[0])
            proba = self.model.predict_proba(X)[0]
            confidence = float(np.max(proba))

            # Rule override untuk kata negatif kuat
            t = text.lower()
            negative_hits = sum(1 for w in NEGATIVE_WORDS if w in t)
            positive_hits = sum(1 for w in POSITIVE_WORDS if w in t)

            if negative_hits > positive_hits:
                label = 0
                confidence = 0.95

        else:
         label, confidence = self._rule_based(text)

        sentiment = "positif" if label == 1 else "negatif"
        return {
            "label": label,
            "sentiment": sentiment,
            "confidence": round(confidence, 4)
        }

    def _rule_based(self, text: str) -> tuple[int, float]:
        t = text.lower()
        pos = sum(1 for w in POSITIVE_WORDS if w in t)
        neg = sum(1 for w in NEGATIVE_WORDS if w in t)
        if pos > neg:
            return 1, min(0.5 + 0.1 * (pos - neg), 0.95)
        elif neg > pos:
            return 0, min(0.5 + 0.1 * (neg - pos), 0.95)
        return 1, 0.52   # default sedikit positif jika seri


# Singleton pattern
_model_instance: SentimentModel | None = None


def get_model() -> SentimentModel:
    global _model_instance
    if _model_instance is None:
        _model_instance = SentimentModel()
    return _model_instance
