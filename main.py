import logging

from logger import setup_logging
from feature_1 import show_devices
from feature_2 import update_indices
from feature_3 import trigger_overload_alert
from feature_4 import calculate_energy_financials

setup_logging()
logger = logging.getLogger(__name__)

DEVICES_LIST = [
    {"id": "M01", "location": "Mechanical Shop A",  "old_index": 12000.0, "new_index": 15500.0, "status": "Normal"},
    {"id": "M02", "location": "Electrical Room B",  "old_index": 8000.0,  "new_index": 14200.0, "status": "Normal"},
    {"id": "M03", "location": "Assembly Line C",    "old_index": 21000.0, "new_index": 28000.0, "status": "Normal"},
    {"id": "M04", "location": "Cooling Tower D",    "old_index": 5000.0,  "new_index": 9800.0,  "status": "Normal"},
]


def display_main_menu():
    """Print the Smart Energy Monitor main menu."""
    print("=" * 50)
    print("SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN".center(50))
    print("=" * 50)
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
    print("3. Kích hoạt trạng thái cảnh báo quá tải")
    print("4. Tính tổng lượng điện & Chi phí năng lượng")
    print("5. Thoát chương trình")
    print("=" * 50)


def main():
    """Entry point — run the Smart Energy Monitor CLI."""
    logger.info("Smart Energy Monitor khởi động.")

    while True:
        display_main_menu()

        try:
            choice = int(input("Mời chọn chức năng (1-5): ").strip())
            if choice not in range(1, 6):
                raise ValueError("Out of range")
        except ValueError:
            logger.error("ERR-E05 — Người dùng nhập lựa chọn menu không hợp lệ.")
            print("[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")
            continue

        match choice:
            case 1:
                show_devices(DEVICES_LIST)
            case 2:
                update_indices(DEVICES_LIST)
            case 3:
                trigger_overload_alert(DEVICES_LIST)
            case 4:
                tong_kwh, chiet_khau, tong_tien = calculate_energy_financials(DEVICES_LIST)
                print("-" * 45)
                print(f"  Tổng điện tiêu thụ   : {tong_kwh:>12,.1f} kWh")
                print(f"  Đơn giá              : {3000:>12,} VND/kWh")
                print(f"  Chiết khấu           : {chiet_khau * 100:>11.0f}%")
                print(f"  Tổng tiền sau CK     : {tong_tien:>12,.0f} VND")
                print("-" * 45)
            case 5:
                logger.info("Kỹ thuật viên thoát chương trình.")
                print("Đã thoát chương trình. Hẹn gặp lại!")
                break


if __name__ == "__main__":
    main()
