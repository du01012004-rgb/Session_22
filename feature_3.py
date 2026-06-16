import logging

from exceptions import DeviceNotFoundError, AlreadyOverloadError

logger = logging.getLogger(__name__)

OVERLOAD_THRESHOLD = 5_000.0


def trigger_overload_alert(devices_list):
    """Check a device's consumption and switch it to Overload if threshold exceeded.

    Args:
        devices_list (list): List of device dicts, mutated in-place on status change.
    """
    logger.debug("trigger_overload_alert called with %d device(s).", len(devices_list))

    device_id = input("Nhập mã thiết bị cần kiểm tra cảnh báo: ").strip().upper()

    target = None
    for device in devices_list:
        if device["id"] == device_id:
            target = device
            break

    if target is None:
        logger.warning("DeviceNotFoundError - ID: %s", device_id)
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    consumption = target["new_index"] - target["old_index"]
    logger.debug(
        "Device %s — consumption: %.1f kWh, status: %s",
        device_id, consumption, target["status"],
    )

    if consumption <= OVERLOAD_THRESHOLD:
        print(
            f"[Thành công]: Thiết bị {device_id} tiêu thụ {consumption:,.1f} kWh "
            f"— dưới ngưỡng quá tải, trạng thái giữ nguyên."
        )
        return

    if target["status"] == "Overload":
        logger.error(
            "AlreadyOverloadError - Device %s đã ở trạng thái OVERLOAD.", device_id
        )
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return

    target["status"] = "Overload"
    logger.warning(
        "[Cảnh báo]: Thiết bị %s đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!",
        device_id,
    )
    print(f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD.")
