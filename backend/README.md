# Backend - Medical Analyzer API

API RESTful pentru aplicația Medical Analyzer.

## ��� Setup

### 1. Creează mediul virtual
```bash
cd backend
python -m venv venv
```

### 2. Activează mediul virtual
```bash
# Windows Git Bash
source venv/Scripts/activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalează dependențele
```bash
pip install -r requirements.txt
```

### 4. Configurează variabilele de mediu
```bash
cp .env.example .env
# Editează .env cu datele tale
```

### 5. Rulează serverul
```bash
uvicorn app.main:app --reload
```

API va fi disponibil la: `http://localhost:8000`
Documentație interactivă: `http://localhost:8000/docs`

## ��� Structură
```
backend/
├── app/
│   ├── api/              # Endpoints REST
│   ├── models/           # Modele SQLAlchemy
│   ├── services/         # Logică business
│   │   ├── ocr_service.py      # Scanare PDF/Imagini
│   │   ├── ai_service.py       # Predicții AI
│   │   └── price_scraper.py    # Scraping prețuri
│   └── utils/            # Funcții helper
├── tests/                # Unit tests
└── uploads/              # Fișiere uploadate
```

## ��� Endpoints Principale

- `POST /api/upload` - Upload analiză (PDF/Foto)
- `GET /api/analyses` - Lista analize
- `GET /api/analyses/{id}` - Detalii analiză
- `POST /api/predict` - Predicție boală
- `GET /api/prices` - Comparare prețuri analize
