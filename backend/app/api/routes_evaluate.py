from fastapi import APIRouter
from pydantic import BaseModel
from typing import Literal
from app.compiler.pipeline import CompilerPipeline
from app.compiler.evaluation.evaluator import Evaluator

router = APIRouter()


class EvaluateRequest(BaseModel):
    mode: Literal['fast', 'quality'] = 'quality'


@router.post('/evaluate')
def evaluate(req: EvaluateRequest) -> dict:
    evaluator = Evaluator(CompilerPipeline())
    return evaluator.run(mode=req.mode)
