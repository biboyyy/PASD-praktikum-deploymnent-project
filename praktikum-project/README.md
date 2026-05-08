# 🚀 Praktikum Deployment API & Containerization
**Mata Kuliah:** Perancangan Aplikasi Sains Data  
**Topik:** FastAPI + Docker untuk ML System

---

## 📁 Struktur Project

```
sentiment-api/
├── app/
│   ├── main.py              ← Entry point FastAPI
│   ├── models/
│   │   └── sentiment_model.py   ← Wrapper ML model
│   ├── schemas/
│   │   └── prediction.py        ← Pydantic request/response
│   ├── services/
│   │   └── prediction_service.py ← Business logic
│   ├── routers/
│   │   ├── predict.py           ← Endpoint /predict
│   │   └── health.py            ← Endpoint /health
│   └── utils/
│       └── logger.py            ← Logging helper
├── models/                  ← File pkl model (diisi setelah training)
├── data/
│   └── reviews_dataset.csv  ← Dataset sentimen Bahasa Indonesia
├── notebooks/
│   └── 01_train_model.ipynb ← Notebook training
├── tests/
│   └── test_api.py          ← Unit tests
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

## ⚡ Langkah Pengerjaan

### Step 1 – Training Model
```bash
cd notebooks/
jupyter notebook 01_train_model.ipynb
# Jalankan semua cell → model tersimpan di models/
```

### Step 2 – Jalankan API Lokal
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
# Buka: http://localhost:8000/docs
```

### Step 3 – Testing
```bash
pytest tests/ -v
```

### Step 4 – Build Docker Image
```bash
docker build -t sentiment-api:latest .
docker run -p 8000:8000 sentiment-api:latest
```

### Step 5 – Docker Compose
```bash
# Production
docker compose up -d

# Development (hot-reload)
docker compose --profile dev up api-dev
```

---

## 🧪 Contoh Request (curl)

```bash
# Single predict
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Produk sangat bagus dan pengiriman cepat!"}'

# Batch predict
curl -X POST http://localhost:8000/api/v1/predict/batch \
  -H "Content-Type: application/json" \
  -d '{
    "reviews": [
      {"text": "Mantap, recommended!"},
      {"text": "Kecewa, barang rusak."}
    ]
  }'
```

---

## 📋 Checklist Pengumpulan

- [ ] Notebook training lengkap + output evaluasi model
- [ ] API berjalan dan endpoint `/docs` dapat diakses
- [ ] Semua unit test lulus (`pytest tests/ -v`)
- [ ] Docker image berhasil di-build
- [ ] `docker compose up` berhasil dijalankan
- [ ] Screenshot Swagger UI dan hasil pengujian
- [ ] Link repository GitHub

---

## 💡 Tips

- Gunakan `http://localhost:8000/docs` (Swagger UI) untuk testing interaktif
- Jika model pkl belum ada, API akan menggunakan **rule-based fallback** otomatis
- Lihat logs container: `docker compose logs -f api`
