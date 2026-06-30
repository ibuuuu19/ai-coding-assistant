"""
api.py — Serveur FastAPI pour l'AI Coding Assistant
Expose toutes les fonctionnalités via des endpoints REST.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from assistant import (
    generate_code,
    explain_code,
    debug_code,
    optimize_code,
    convert_code,
    generate_documentation,
    generate_tests,
)

app = FastAPI(
    title="AI Coding Assistant API",
    description="API pour générer, expliquer, déboguer et convertir du code grâce à Claude.",
    version="1.0.0"
)

# CORS — permet les appels depuis le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─────────────────────────────────────────────
# SCHEMAS DE REQUÊTES
# ─────────────────────────────────────────────

class GenerateRequest(BaseModel):
    language: str
    description: str

class CodeRequest(BaseModel):
    code: str

class ConvertRequest(BaseModel):
    code: str
    source_lang: str
    target_lang: str


# ─────────────────────────────────────────────
# ENDPOINTS
# ─────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "AI Coding Assistant API is running 🚀"}


@app.post("/generate")
def api_generate(req: GenerateRequest):
    """Génère du code à partir d'une description en langage naturel."""
    try:
        result = generate_code(req.language, req.description)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/explain")
def api_explain(req: CodeRequest):
    """Explique un bloc de code."""
    try:
        result = explain_code(req.code)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/debug")
def api_debug(req: CodeRequest):
    """Détecte les bugs dans le code."""
    try:
        result = debug_code(req.code)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/optimize")
def api_optimize(req: CodeRequest):
    """Optimise le code fourni."""
    try:
        result = optimize_code(req.code)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/convert")
def api_convert(req: ConvertRequest):
    """Convertit du code d'un langage vers un autre."""
    try:
        result = convert_code(req.code, req.source_lang, req.target_lang)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/document")
def api_document(req: CodeRequest):
    """Génère la documentation d'un code."""
    try:
        result = generate_documentation(req.code)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/test")
def api_test(req: CodeRequest):
    """Génère des tests unitaires pour un code."""
    try:
        result = generate_tests(req.code)
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
