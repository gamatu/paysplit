from types import SimpleNamespace

from app.services.split_engine import calculate_split


def test_successful_salary_split():

    rules = [
        SimpleNamespace(
            id=1,
            name="Investment",
            rule_type="percentage",
            percentage=10,
            amount_kobo=None,
            destination_type="wallet",
            wallet_id=1,
            beneficiary_id=None,
            is_active=True
        ),
        SimpleNamespace(
            id=2,
            name="Mother",
            rule_type="fixed",
            percentage=None,
            amount_kobo=10_000_000,
            destination_type="beneficiary",
            wallet_id=None,
            beneficiary_id=1,
            is_active=True
        ),
        SimpleNamespace(
            id=3,
            name="Brother",
            rule_type="fixed",
            percentage=None,
            amount_kobo=5_000_000,
            destination_type="beneficiary",
            wallet_id=None,
            beneficiary_id=2,
            is_active=True
        ),
        SimpleNamespace(
            id=4,
            name="Emergency Savings",
            rule_type="fixed",
            percentage=None,
            amount_kobo=20_000_000,
            destination_type="wallet",
            wallet_id=1,
            beneficiary_id=None,
            is_active=True
        )
    ]

    result = calculate_split(60_000_000, rules)

    assert result["salary_kobo"] == 60_000_000
    assert result["total_allocated_kobo"] == 41_000_000
    assert result["remaining_balance_kobo"] == 19_000_000
    assert len(result["allocations"]) == 4


def test_rejects_allocations_above_salary():

    rules = [
        SimpleNamespace(
            id=1,
            name="Savings",
            rule_type="fixed",
            percentage=None,
            amount_kobo=70_000_000,
            destination_type="wallet",
            wallet_id=1,
            beneficiary_id=None,
            is_active=True
        )
    ]

    try:
        calculate_split(60_000_000, rules)
        assert False, "Expected ValueError"
    except ValueError as error:
        assert "exceed" in str(error)
