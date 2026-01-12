def formatRupiah(amount: int) -> str:
    return f"{amount:,}".replace(",", ".")
