from decimal import Decimal, ROUND_HALF_UP


def calculate_split(salary_kobo: int, rules: list):
    if salary_kobo <= 0:
        raise ValueError("Salary must be greater than zero")

    allocations = []
    total_allocated = 0

    for rule in rules:

        if not rule.is_active:
            continue

        if rule.rule_type == "fixed":
            amount = rule.amount_kobo

        elif rule.rule_type == "percentage":
            percentage = Decimal(str(rule.percentage))

            calculated_amount = (
                Decimal(salary_kobo) * percentage / Decimal("100")
            )

            amount = int(
                calculated_amount.quantize(
                    Decimal("1"),
                    rounding=ROUND_HALF_UP
                )
            )

        else:
            raise ValueError("Invalid split rule type")

        if amount is None or amount <= 0:
            raise ValueError("Invalid allocation amount")

        allocations.append({
            "rule_id": rule.id,
            "rule_name": rule.name,
            "destination_type": rule.destination_type,
            "wallet_id": rule.wallet_id,
            "beneficiary_id": rule.beneficiary_id,
            "amount_kobo": amount
        })

        total_allocated += amount

    if total_allocated > salary_kobo:
        raise ValueError(
            "Total split allocations exceed available salary"
        )

    remaining_balance = salary_kobo - total_allocated

    return {
        "salary_kobo": salary_kobo,
        "total_allocated_kobo": total_allocated,
        "remaining_balance_kobo": remaining_balance,
        "allocations": allocations
    }
