from utils.time_helper import parse_datetime
from tabulate import tabulate


def print_message(message):
    print(tabulate([[message]], tablefmt="grid"))


def check_duplicate_id(flight_id, flights):
    flight_id = flight_id.strip().upper()

    for f in flights:
        if f["flight_id"] == flight_id:
            return True
    return False


def add_flight(flights):
    print_message("TIẾP NHẬN CHUYẾN BAY MỚI")

    flight_id = input("Nhập mã chuyến bay: ").strip().upper()

    if check_duplicate_id(flight_id, flights):
        print_message("Mã chuyến bay đã tồn tại!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
        duration = int(input("Nhập số phút bay: "))

        parse_datetime(depart_time)
    except ValueError:
        print_message("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    flights.append(
        {
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time,
            "duration_min": duration,
        }
    )

    print_message(f">> Thêm chuyến bay {flight_id} thành công!")
