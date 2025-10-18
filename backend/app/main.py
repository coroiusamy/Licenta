from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes

app = FastAPI(
    title="Medical Analyzer API",
    description="API pentru centralizator analize medicale",
    version="1.0.0"
)

# CORS pentru frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # În producție, specifică domeniile exacte
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(routes.router, prefix="/api", tags=["analyses"])

@app.get("/")
async def root():
    return {
        "message": "Medical Analyzer API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
