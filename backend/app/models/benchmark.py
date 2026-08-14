from pydantic import BaseModel


class Benchmark(BaseModel):
    model: str
    coding: int
    reasoning: int
    math: int
    writing: int
    speed: int
    cost: str
    context_window: str