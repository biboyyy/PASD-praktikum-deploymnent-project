"""
Test Praktikum – Sentiment Analysis API
Jalankan: pytest tests/ -v
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ── Health & Root ──────────────────────────────────────────────────────────

def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.json()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


# ── Single Predict ─────────────────────────────────────────────────────────

def test_predict_positive():
    r = client.post("/api/v1/predict", json={"text": "Produk bagus, pengiriman cepat, puas!"})
    assert r.status_code == 200
    data = r.json()
    assert data["sentiment"] == "positif"
    assert data["label"] == 1
    assert 0.0 <= data["confidence"] <= 1.0


def test_predict_negative():
    r = client.post("/api/v1/predict", json={"text": "Kecewa, barang rusak dan palsu!"})
    assert r.status_code == 200
    data = r.json()
    assert data["sentiment"] == "negatif"
    assert data["label"] == 0


def test_predict_with_product_id():
    payload = {"text": "Mantap sekali produknya!", "product_id": "PROD-123"}
    r = client.post("/api/v1/predict", json=payload)
    assert r.status_code == 200
    assert r.json()["product_id"] == "PROD-123"


def test_predict_too_short():
    """Teks terlalu pendek harus gagal validasi (422)."""
    r = client.post("/api/v1/predict", json={"text": "ok"})
    assert r.status_code == 422


def test_predict_missing_text():
    r = client.post("/api/v1/predict", json={})
    assert r.status_code == 422


# ── Batch Predict ──────────────────────────────────────────────────────────

def test_predict_batch():
    payload = {
        "reviews": [
            {"text": "Produk sangat bagus dan memuaskan!"},
            {"text": "Barang jelek, kecewa banget."},
            {"text": "Lumayan, sesuai harga lah."}
        ]
    }
    r = client.post("/api/v1/predict/batch", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["total"] == 3
    assert "positive_count" in data
    assert "negative_count" in data
    assert data["positive_count"] + data["negative_count"] == 3


def test_predict_batch_response_structure():
    payload = {"reviews": [{"text": "Produk bagus banget rekomen!"}]}
    r = client.post("/api/v1/predict/batch", json=payload)
    result = r.json()["results"][0]
    for field in ["text", "sentiment", "confidence", "label"]:
        assert field in result
