from pydantic import BaseModel
from typing import Dict, List, Tuple


class Package(BaseModel):
    id: str
    warehouse: str
    destination: Tuple[float, float]


class SimulationInput(BaseModel):
    warehouses: Dict[str, Tuple[float, float]]
    agents: Dict[str, Tuple[float, float]]
    packages: List[Package]


class AgentReport(BaseModel):
    packages_delivered: int
    total_distance: float
    efficiency: float


class SimulationResponse(BaseModel):
    report: Dict[str, AgentReport]
    best_agent: str
