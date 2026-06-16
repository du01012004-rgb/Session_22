class DeviceNotFoundError(KeyError):
    """Raised when a device ID does not exist in devices_list. (ERR-E01)"""


class IndexOrderError(ValueError):
    """Raised when new_index is less than old_index. (ERR-E02)"""


class InvalidIndexError(ValueError):
    """Raised when an energy index is not a valid non-negative number. (ERR-E03)"""


class AlreadyOverloadError(Exception):
    """Raised when a device is already in Overload state. (ERR-E04)"""
