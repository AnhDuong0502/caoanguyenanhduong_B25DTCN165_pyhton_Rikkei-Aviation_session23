from datetime import datetime, timedelta

from tabulate import tabulate


def parse_datetime(time_str):
    return datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")


def calculate_eta(flights, flight_id):
    flight_id = flight_id.strip().upper()

    for f in flights:
        if f["flight_id"] == flight_id:
            depart = parse_datetime(f["depart_time"])
            eta = depart + timedelta(minutes=f["duration_min"])

            print(
                tabulate(
                    [
                        ["Mã chuyến bay", flight_id],
                        ["Cất cánh", f["depart_time"]],
                        ["ETA", eta],
                    ],
                    tablefmt="grid",
                )
            )
            return

    print(tabulate([["Không tìm thấy chuyến bay!"]], tablefmt="grid"))
