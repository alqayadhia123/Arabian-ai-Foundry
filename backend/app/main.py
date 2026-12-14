"""Minimal API foundation for Arabian AI Foundry."""
from fastapi import FastAPI, HTTPException
from app.catalog import STAGES
from app.registry import router as registry_router

app = FastAPI(title="Arabian AI Foundry API", description="Arabic-first, evidence-driven LLM engineering workspace.", version="0.2.0-dev")
app.include_router(registry_router)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "arabian-ai-foundry-api", "version": "0.2.0-dev"}


@app.get("/api/v1/stages", tags=["catalog"])
def list_stages() -> dict[str, object]:
    return {"items": STAGES, "total": len(STAGES)}


@app.get("/api/v1/stages/{stage_id}", tags=["catalog"])
def get_stage(stage_id: str) -> dict[str, object]:
    for stage in STAGES:
        if stage["id"] == stage_id:
            return stage
    raise HTTPException(status_code=404, detail="Stage not found")
