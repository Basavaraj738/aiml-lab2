routes = {
    "Route_A": {"goal_reached": True, "distance": 500, "time": 10, "congestion": 8},
    "Route_B": {"goal_reached": True, "distance": 650, "time": 7, "congestion": 2},
    "Route_C": {"goal_reached": False, "distance": 200, "time": 3, "congestion": 1}
}
goal_choice = next(r for r, d in routes.items() if d["goal_reached"])

def utility(d):
    return -(0.4*d["distance"]/100 + 0.4*d["time"] + 0.2*d["congestion"])

utility_choice = max(
    (r for r in routes if routes[r]["goal_reached"]),
    key=lambda r: utility(routes[r])
)
print("Goal-Based Choice:", goal_choice)
print("Utility-Based Choice:", utility_choice)
