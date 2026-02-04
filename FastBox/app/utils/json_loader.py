import json
from app.models.schemas import SimulationInput


def load_from_json(file_path: str) -> SimulationInput:
    """
    Load simulation input from JSON file
    """
    with open(file_path, "r") as f:
        data = json.load(f)

    return SimulationInput(**data)
