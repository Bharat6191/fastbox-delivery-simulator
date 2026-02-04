from app.utils.distance import euclidean
import json
import os


def assign_packages(agents, warehouses, packages):
    assignments = {agent: [] for agent in agents}

    for pkg in packages:
        warehouse_location = warehouses[pkg.warehouse]

        nearest_agent = min(
            agents, key=lambda agent: euclidean(agents[agent], warehouse_location)
        )

        assignments[nearest_agent].append(pkg)

    return assignments


def run_simulation(data):
    warehouses = data.warehouses
    agents = data.agents
    packages = data.packages

    assignments = assign_packages(agents, warehouses, packages)
    report = {}

    for agent, pkgs in assignments.items():
        current_position = agents[agent]
        total_distance = 0.0

        for pkg in pkgs:
            wh_pos = warehouses[pkg.warehouse]
            dest = pkg.destination

            total_distance += euclidean(current_position, wh_pos)
            total_distance += euclidean(wh_pos, dest)

            current_position = dest

        delivered = len(pkgs)
        efficiency = round(total_distance / delivered, 2) if delivered else 0

        report[agent] = {
            "packages_delivered": delivered,
            "total_distance": round(total_distance, 2),
            "efficiency": efficiency,
        }

    best_agent = min(
        (a for a in report if report[a]["packages_delivered"] > 0),
        key=lambda a: report[a]["efficiency"],
    )

    # ✅ ADD THIS BLOCK (THIS IS THE FIX)
    final_report = report.copy()
    final_report["best_agent"] = best_agent

    BASE_DIR = os.getcwd()  # project root
    report_path = os.path.join(BASE_DIR, "report.json")
    print("Report saved at:", report_path)
    with open(report_path, "w") as f:
        json.dump(final_report, f, indent=4)

    return final_report
