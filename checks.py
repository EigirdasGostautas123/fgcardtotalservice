import os
from collections import defaultdict


def check_transactions(items, card_total_limit=None):
    """Flag every transaction on a card whose batch total exceeds the limit."""
    if card_total_limit is None:
        card_total_limit = int(os.environ["CARD_TOTAL_LIMIT"])
    card_total_limit = int(card_total_limit)
    totals = defaultdict(int)
    parsed = []
    for transaction in items:
        parts = transaction.split("-")
        if len(parts) == 3 and parts[0].isdigit():
            amount, card = int(parts[0]), parts[1]
            totals[card] += amount
            parsed.append((transaction, card))
        else:
            parsed.append((transaction, None))
    results = []
    for transaction, card in parsed:
        reason = "card total over limit" if card is not None and totals[card] > card_total_limit else None
        results.append({"transaction": transaction, "reason": reason})
    return results
