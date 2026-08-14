from pydantic import BaseModel


class ModelCost(BaseModel):
    model: str
    estimated_input_cost: float
    estimated_output_cost: float
    estimated_total_cost: float