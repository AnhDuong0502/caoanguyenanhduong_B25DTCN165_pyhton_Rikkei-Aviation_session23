import os

from tabulate import tabulate


def print_message(message):
    print(tabulate([[message]], tablefmt="grid"))


def create_log_folder():
    folder = "aviation_logs"

    if os.path.exists(folder):
        print_message("[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo")
        return

    try:
        os.mkdir(folder)
        print_message("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...")
        print_message("[SYSTEM] Tạo thư mục thành công!")
    except FileExistsError:
        print_message("[SYSTEM] Thư mục đã tồn tại")
