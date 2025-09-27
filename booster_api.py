from fastapi import FastAPI
from booster_core import booster_pipeline
from pydantic import BaseModel
from agents.context import BoosterContext


ctx = BoosterContext()

app = FastAPI()

class BoosterRequest(BaseModel):
    user_input: str
    structure: dict
    context: dict

@app.post("/boost")
def boost_logic(req: BoosterRequest):
    ctx.state.update(req.context)
    return booster_pipeline(req.user_input, req.structure, ctx.as_dict())