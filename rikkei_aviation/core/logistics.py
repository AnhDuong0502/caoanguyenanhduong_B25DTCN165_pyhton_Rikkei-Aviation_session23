import math

from tabulate import tabulate


def show_flights(flights):
    if not flights:
        print(tabulate([["Không có dữ liệu chuyến bay."]], tablefmt="grid"))
        return

    table = []
    for i, f in enumerate(flights, 1):
        water = math.ceil(f["passengers"] / 10)
        table.append(
            [
                i,
                f["flight_id"],
                f["depart_time"],
                f["passengers"],
                f"{water} thùng nước",
            ]
        )

    print(
        tabulate(
            table,
            headers=["STT", "Mã", "Khởi hành", "Số khách", "Dự phòng"],
            tablefmt="grid",
            showindex=False,
        )
    )
