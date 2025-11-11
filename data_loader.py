# data_loader.py
def load_airports_and_routes():
    airports = ["DEL", "MUM", "BLR", "HYD", "KOL"]

    # Graph: source: {destination: distance}
    routes = {
        "DEL": {"MUM": 1150, "KOL": 1300},
        "MUM": {"DEL": 1150, "BLR": 980},
        "BLR": {"MUM": 980, "HYD": 570},
        "HYD": {"BLR": 570, "KOL": 950},
        "KOL": {"DEL": 1300, "HYD": 950}
    }

    return airports, routes
