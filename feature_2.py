import logging

from exceptions import DeviceNotFoundError, InvalidIndexError, IndexOrderError

logger = logging.getLogger(__name__)


def _get_valid_index(prompt):
    """Prompt until a valid non-negative float is entered.

    Args:
        prompt (str): Input prompt text.

    Returns:
        float: Validated non-negative number.
    """
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                raise InvalidIndexError(f"Value {value} is negative.")
            return value
        except ValueError:
            logger.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện.")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
        except InvalidIndexError:
            logger.error("[Lỗi]: Chỉ số điện âm — vi phạm ràng buộc ERR-E03.")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")


def update_indices(devices_list):
    """Update old_index and new_index for a given device (in-place).

    Args:
        devices_list (list): List of device dicts, mutated directly.
    """
    logger.debug("update_indices called with %d device(s).", len(devices_list))

    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip().upper()
    if not device_id:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    target = None
    for device in devices_list:
        if device["id"] == device_id:
            target = device
            break

    if target is None:
        logger.warning("DeviceNotFoundError - ID: %s", device_id)
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return

    old_index = _get_valid_index("Nhập chỉ số cũ (kWh): ")

    while True:
        new_index = _get_valid_index("Nhập chỉ số mới (kWh): ")
        if new_index < old_index:
            logger.error(
                "IndexOrderError - Device %s: new=%.1f < old=%.1f",
                device_id, new_index, old_index,
            )
            print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
        else:
            break

    target["old_index"] = old_index
    target["new_index"] = new_index
    logger.info("[Thành công]: Đã check-in số liệu cho thiết bị %s.", device_id)
    print(f"[Thành công]: Đã cập nhật chỉ số điện cho thiết bị {device_id}.")
