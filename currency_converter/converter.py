from decimal import Decimal, ROUND_HALF_UP
from typing import Dict


class CurrencyConverter:
    """
    High-precision currency converter using Decimal arithmetic.
    """

    def __init__(self, rates: Dict[str, Decimal]):
        if not rates:
            raise ValueError("Rates dictionary cannot be empty")
        # Normalize all currency codes to uppercase
        self.rates = {k.upper(): Decimal(str(v)) for k, v in rates.items()}

    def convert(self, amount, from_currency: str, to_currency: str) -> Decimal:
        """
        Convert amount from one currency to another.

        :param amount: Amount to convert
        :param from_currency: Source currency code
        :param to_currency: Target currency code
        :return: Converted amount as Decimal, rounded to 2 decimal places
        """
        amount = Decimal(str(amount))
        if amount < 0:
            raise ValueError("Amount cannot be negative")

        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        if from_currency not in self.rates:
            raise ValueError(f"Unsupported currency: {from_currency}")
        if to_currency not in self.rates:
            raise ValueError(f"Unsupported currency: {to_currency}")

        # Convert to base
        base_amount = amount / self.rates[from_currency]
        converted = base_amount * self.rates[to_currency]

        # Round to 2 decimals
        return converted.quantize(Decimal("0.00"), rounding=ROUND_HALF_UP)
