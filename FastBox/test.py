import argparse
from app.services.simulator import run_simulation
from app.models.schemas import SimulationInput, Package
from app.utils.json_loader import load_from_json


def run_using_json():
    print("\n--- Running Simulation Using JSON File ---")
    data = load_from_json("app/data/data.json")
    report, best_agent = run_simulation(data)

    print(report)
    print("Best Agent:", best_agent)


def run_using_manual():
    print("\n--- Running Simulation Using Manual Input ---")
    data = SimulationInput(
        warehouses={"W1": (0, 0), "W2": (50, 50), "W3": (100, 100)},
        agents={"A1": (5, 5), "A2": (60, 60), "A3": (95, 95)},
        packages=[
            Package(id="P1", warehouse="W1", destination=(30, 30)),
            Package(id="P2", warehouse="W2", destination=(70, 70)),
            Package(id="P3", warehouse="W3", destination=(105, 105)),
            Package(id="P4", warehouse="W1", destination=(10, 10)),
            Package(id="P5", warehouse="W2", destination=(40, 40)),
        ],
    )
    report, best_agent = run_simulation(data)

    print(report)
    print("Best Agent:", best_agent)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FastBox Simulation Runner")
    parser.add_argument(
        "--mode",
        choices=["json", "manual"],
        required=True,
        help="Choose input mode: json or manual",
    )

    args = parser.parse_args()

    if args.mode == "json":
        run_using_json()
    elif args.mode == "manual":
        run_using_manual()
