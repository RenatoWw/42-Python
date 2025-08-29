def format_cents(number: int) -> str:
    "A function that receive a integer and returns the currency string"
    num = number * -1 if number < 0 else number 
    return (
        f"[{'+' if number >= 0 else '-'}] R$ {(num / 100):,.2f}".replace(".", ";")
        .replace(",", ".")
        .replace(";", ",")
    )