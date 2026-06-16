import logging

logger = logging.getLogger(__name__)

PRICE_PER_KWH = 3_000
DISCOUNT_THRESHOLD = 50_000.0
DISCOUNT_RATE = 0.03


def calculate_energy_financials(devices_list):
    """Calculate total consumption, discount rate, and final cost after discount.

    This function ONLY computes and returns. All display is handled by the caller.

    Args:
        devices_list (list): List of device dicts.

    Returns:
        tuple: (tong_kwh_tieu_thu: float,
                phan_tram_chiet_khau: float,
                tong_tien_sau_chiet_khau: float)
    """
    logger.debug(
        "calculate_energy_financials called for %d device(s).", len(devices_list)
    )

    if not devices_list:
        logger.warning("calculate_energy_financials: danh sách thiết bị rỗng.")
        return (0.0, 0.0, 0.0)

    tong_kwh_tieu_thu = sum(
        device["new_index"] - device["old_index"] for device in devices_list
    )

    phan_tram_chiet_khau = DISCOUNT_RATE if tong_kwh_tieu_thu >= DISCOUNT_THRESHOLD else 0.0

    tong_tien_goc = tong_kwh_tieu_thu * PRICE_PER_KWH
    tong_tien_sau_chiet_khau = tong_tien_goc * (1 - phan_tram_chiet_khau)

    logger.info(
        "Financials — Total: %.1f kWh | Discount: %.0f%% | Final cost: %,.0f VND",
        tong_kwh_tieu_thu,
        phan_tram_chiet_khau * 100,
        tong_tien_sau_chiet_khau,
    )
    return (tong_kwh_tieu_thu, phan_tram_chiet_khau, tong_tien_sau_chiet_khau)
