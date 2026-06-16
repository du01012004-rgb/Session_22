import logging

logger = logging.getLogger(__name__)


def show_devices(devices_list):
    """Display all monitoring devices as a formatted console table.

    Args:
        devices_list (list): List of device dicts.
    """
    logger.debug("show_devices called with %d device(s).", len(devices_list))

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    col_id       = 14
    col_location = 26
    col_old      = 12
    col_new      = 12
    col_status   = 10

    header = (
        f"{'MÃ THIẾT BỊ':<{col_id}}"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<{col_location}}"
        f"{'CHỈ SỐ CŨ':>{col_old}}"
        f"{'CHỈ SỐ MỚI':>{col_new}}"
        f"{'TRẠNG THÁI':>{col_status}}"
    )
    separator = "-" * (col_id + col_location + col_old + col_new + col_status)

    print(separator)
    print(header)
    print(separator)
    for device in devices_list:
        row = (
            f"{device['id']:<{col_id}}"
            f"{device['location']:<{col_location}}"
            f"{device['old_index']:>{col_old},.1f}"
            f"{device['new_index']:>{col_new},.1f}"
            f"{device['status']:>{col_status}}"
        )
        print(row)
    print(separator)
