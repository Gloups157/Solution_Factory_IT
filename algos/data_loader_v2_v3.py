import csv
import os
from typing import List
from models.node import Node
from models.edge import Edge

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
routes_data_path = os.path.join(ROOT_DIR, "Version2_Version3", "routes.txt")
trips_data_path = os.path.join(ROOT_DIR, "Version2_Version3", "trips.txt")
stops_data_path = os.path.join(ROOT_DIR, "Version2_Version3", "stops.txt")
stop_times_data_path = os.path.join(ROOT_DIR, "Version2_Version3", "stop_times.txt")

def load_metro_routes() -> dict[str, str]:
    routes: dict[str, str] = {}
    with open(routes_data_path, "r", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["route_type"] == "1":
                routes[row["route_id"]] = row["route_short_name"]
    return routes