"""A plain in-memory "database" for the demo.
No SQL, no ORM , just a dict. 
"""

vehicles = {}


def add_vehicle(plate, owner):
    vehicles[plate] = {"plate": plate, "owner": owner}
    return vehicles[plate]


def get_vehicle(plate):
    return vehicles.get(plate)


def delete_vehicle(plate):
    return vehicles.pop(plate, None)


def clear_all():
    vehicles.clear()
