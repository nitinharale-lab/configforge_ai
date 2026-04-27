from fastapi import APIRouter
from pydantic import BaseModel
from typing import Literal
from app.compiler.pipeline import CompilerPipeline

router = APIRouter()
pipeline = CompilerPipeline()


class GenerateRequest(BaseModel):
    prompt: str
    mode: Literal['fast', 'quality'] = 'quality'


@router.post('/generate')
def generate(req: GenerateRequest) -> dict:
    return pipeline.run(req.prompt, mode=req.mode)
