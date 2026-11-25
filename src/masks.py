def get_mask_card_number(card_number: str) -> str:
    """
    Маскирует номер карты, оставляя видимыми первые 6 и последние 4 цифры.
    Формат вывода: XXXX XX** **** XXXX.
    """
    if not isinstance(card_number, str) or not card_number.isdigit() or len(card_number) != 16:
        raise ValueError("Номер карты должен быть 16-значной строкой из цифр.")

    first_six = card_number[:6]
    last_four = card_number[-4:]

    masked_number = f"{first_six[:4]} {first_six[4:]}** **** {last_four}"
    return masked_number


def get_mask_account(account_number: str) -> str:
    """
    Маскирует номер счета, оставляя видимыми только последние 4 цифры.
    Формат вывода: **XXXX.
    """
    if len(account_number) < 4:
        return f"**{account_number}"

    last_four = account_number[-4:]
    masked_account = f"**{last_four}"
    return masked_account
