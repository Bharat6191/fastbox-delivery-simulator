from fastapi import APIRouter
from app.models.schemas import SimulationInput, SimulationResponse
from app.services.simulator import run_simulation
import json

router = APIRouter()


@router.post("/", response_model=SimulationResponse)
def simulate(data: SimulationInput):
    print("Received simulation data:", data)
    final_report = run_simulation(data)
    return {
        "report": {k: v for k, v in final_report.items() if k != "best_agent"},
        "best_agent": final_report["best_agent"],
    }
