from checks import check_transactions


def test_card_total_just_under_limit_is_clear():
    items = ["4000-1234-UK", "4399-1234-UK"]
    out = check_transactions(items, card_total_limit=8400)
    assert [r["reason"] for r in out] == [None, None]


def test_card_total_exactly_at_limit_is_clear():
    items = ["4000-1234-UK", "4400-1234-UK"]
    out = check_transactions(items, card_total_limit=8400)
    assert [r["reason"] for r in out] == [None, None]


def test_card_total_over_limit_flags_every_transaction_for_card():
    items = ["5000-1234-UK", "3401-1234-UK", "100-9999-US"]
    out = check_transactions(items, card_total_limit=8400)
    assert [r["reason"] for r in out] == ["card total over limit", "card total over limit", None]
