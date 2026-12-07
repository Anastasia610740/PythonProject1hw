from src.masks import get_mask_card_number, get_mask_account


def mask_account_card(card_info: str) -> str:
    """Принимает строку вида 'Visa Platinum 7000792289606361' или
    'Счет 73654108430135874305' и возвращает её с замаскированным номером."""
    if not card_info.strip():
        return ""
    name, number = card_info.rsplit(" ", 1)
    if name.lower() == "счет":
        return f"{name} {get_mask_account(number)}"
    return f"{name} {get_mask_card_number(number)}"


def get_date(date_str: str) -> str:
    """Принимает строку с датой в формате '2024-03-11T02:26:18.671407'
    и возвращает строку с датой в формате 'ДД.ММ.ГГГГ' (например, '11.03.2024')."""
    date_part = date_str.split("T")[0]  # берём только часть до 'T': '2024-03-11'
    year, month, day = date_part.split("-")
    return f"{day}.{month}.{year}"
