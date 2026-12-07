from main import calculate_balance, find_transactions, get_amount

def test_calculate_balance():
    assert calculate_balance(5000, 2000) == 3000


def test_zero_balance():
    assert calculate_balance(2000, 2000) == 0


def test_negative_balance():
    assert calculate_balance(1000, 2000) == -1000


def test_search_by_category():
    transactions = [
        {
            "type": "Expense",
            "amount": 500,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-06"
        }
    ]

    results = find_transactions(transactions, "food")

    assert len(results) == 1
    assert results[0]["category"] == "Food"


def test_search_no_result():
    transactions = [
        {
            "type": "Expense",
            "amount": 500,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-06"
        }
    ]

    results = find_transactions(transactions, "Travel")

    assert results == []
def test_get_amount_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "500")

    assert get_amount() == 500


def test_get_amount_invalid_then_valid(monkeypatch):
    inputs = iter(["abc", "500"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert get_amount() == 500


def test_get_amount_negative_then_valid(monkeypatch):
    inputs = iter(["-100", "500"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert get_amount() == 500
