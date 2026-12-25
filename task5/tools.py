
def calculate_downtime(hours, cost_per_hour):
    """
    Calculate the financial loss caused by equipment downtime.
    """

    if hours < 0 or cost_per_hour < 0:
        raise ValueError("Hours and cost per hour cannot be negative.")

    total_loss = hours * cost_per_hour

    return {
        "downtime_hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_downtime_loss": round(total_loss, 2)
    }


def estimate_repair_cost(labor_hours, hourly_rate, parts_cost):
    """
    Estimate repair expenses using labor and spare-parts costs.
    """

    if labor_hours < 0 or hourly_rate < 0 or parts_cost < 0:
        raise ValueError("Repair cost values cannot be negative.")

    labor_cost = labor_hours * hourly_rate
    total_cost = labor_cost + parts_cost

    return {
        "labor_hours": labor_hours,
        "hourly_rate": hourly_rate,
        "labor_cost": round(labor_cost, 2),
        "parts_cost": round(parts_cost, 2),
        "total_repair_cost": round(total_cost, 2)
    }


def generate_summary(equipment, issue, action_taken, status):
    """
    Generate a structured maintenance report summary.
    """

    allowed_statuses = ["Pending", "In Progress", "Completed"]

    if status not in allowed_statuses:
        raise ValueError(
            f"Status must be one of: {', '.join(allowed_statuses)}"
        )

    if not all([equipment.strip(), issue.strip(), action_taken.strip()]):
        raise ValueError("Equipment, issue and action cannot be empty.")

    # Remove existing trailing full stops to prevent duplicate punctuation.
    clean_action = action_taken.strip().rstrip(".")

    summary = (
        f"{equipment.strip()} experienced {issue.strip()}. "
        f"Action taken: {clean_action}. "
        f"Current status: {status}."
    )

    return {
        "equipment": equipment,
        "issue": issue,
        "action_taken": action_taken,
        "status": status,
        "summary": summary
    }
