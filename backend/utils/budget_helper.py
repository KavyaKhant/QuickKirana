from database.db_connection import run_query


DEFAULT_BUDGET = 5000.00


def get_monthly_spend(u_id):
    """
    Sum of order amounts for the current month.
    """
    query = """
        SELECT COALESCE(SUM(O_amt), 0) AS spent
        FROM `Order`
        WHERE U_id=%s
          AND MONTH(O_date)=MONTH(CURDATE())
          AND YEAR(O_date)=YEAR(CURDATE())
          AND OrderStatus != 'Cancelled'
    """
    rows = run_query(query, (u_id,), fetch=True)
    if rows and rows[0]["spent"]:
        return float(rows[0]["spent"])
    return 0.0


def get_budget_status(u_id, budget=DEFAULT_BUDGET):
    spent = get_monthly_spend(u_id)
    remaining = budget - spent
    percent = min((spent / budget) * 100, 100) if budget > 0 else 0
    return {
        "spent": spent,
        "budget": budget,
        "remaining": remaining,
        "percent": round(percent, 2),
        "over_budget": spent > budget
    }