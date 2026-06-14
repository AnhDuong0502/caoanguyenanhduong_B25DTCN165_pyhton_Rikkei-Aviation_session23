from data.flights import flights
from core.logistics import show_flights
from core.manager import add_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_log_folder
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def print_message(message):
    print(message)


if __name__ == "__main__":

    while True:
        print("""
========== RIKKEI AVIATION SYSTEM ==========
1. Hiển thị lịch trình
2. Thêm chuyến bay
3. Tính ETA
4. Tạo thư mục log
5. Thoát
============================================
""")

        try:
            choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print_message("Vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 1:
                show_flights(flights)

            case 2:
                add_flight(flights)

            case 3:
                flight_id = input("Nhập mã chuyến bay: ")
                calculate_eta(flights, flight_id)

            case 4:
                create_log_folder()

            case 5:
                print_message("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break

            case _:
                print_message("Chọn từ 1-5!")