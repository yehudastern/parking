"""What parking costs."""

FREE_MINUTES = 15
PER_HOUR = 6
DAY = 48


def fee(minutes: int) -> int:
    """The price in shekels: nothing for a short stop, then by the started hour, up to the price of a day."""
    if minutes <= FREE_MINUTES:
        return 0
    hours = -(-minutes // 60)
    return min(hours * PER_HOUR, DAY)
