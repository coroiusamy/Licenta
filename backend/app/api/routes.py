from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import shutil
from pathlib import Path

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/upload")
async def upload_analysis(file: UploadFile = File(...)):
    """
    Upload analiză medicală (PDF sau imagine)
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    # Verifică extensia
    allowed_extensions = {".pdf", ".jpg", ".jpeg", ".png"}
    file_ext = Path(file.filename).suffix.lower()
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid file type. Allowed: {allowed_extensions}"
        )
    
    # Salvează fișierul
    file_path = UPLOAD_DIR / file.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "path": str(file_path)
    }

@router.get("/analyses")
async def get_analyses():
    """
    Returnează lista analizelor
    """
    return {
        "analyses": [],
        "message": "Feature în dezvoltare"
    }

@router.get("/analyses/{analysis_id}")
async def get_analysis(analysis_id: int):
    """
    Returnează detalii despre o analiză specifică
    """
    return {
        "id": analysis_id,
        "message": "Feature în dezvoltare"
    }

@router.post("/predict")
async def predict_disease(analysis_data: dict):
    """
    Predicție boală pe baza analizelor
    """
    return {
        "prediction": "Feature în dezvoltare",
        "confidence": 0.0
    }

@router.get("/prices")
async def compare_prices(analysis_type: str):
    """
    Compară prețuri pentru un tip de analiză
    """
    return {
        "analysis_type": analysis_type,
        "prices": [],
        "message": "Feature în dezvoltare"
    }
