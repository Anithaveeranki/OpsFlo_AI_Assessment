
from pydantic import BaseModel, Field
from typing import Literal


class CalculateDowntimeInput(BaseModel):
    """Input validation for downtime calculation."""

    hours: float = Field(
        ge=0,
        description="Number of equipment downtime hours"
    )

    cost_per_hour: float = Field(
        ge=0,
        description="Financial loss per hour of downtime"
    )


class EstimateRepairCostInput(BaseModel):
    """Input validation for repair cost estimation."""

    labor_hours: float = Field(
        ge=0,
        description="Number of repair labour hours"
    )

    hourly_rate: float = Field(
        ge=0,
        description="Cost per labour hour"
    )

    parts_cost: float = Field(
        ge=0,
        description="Total spare parts cost"
    )


class GenerateSummaryInput(BaseModel):
    """Input validation for maintenance summary generation."""

    equipment: str = Field(
        min_length=1,
        description="Name of the equipment"
    )

    issue: str = Field(
        min_length=1,
        description="Description of the maintenance issue"
    )

    action_taken: str = Field(
        min_length=1,
        description="Maintenance action performed"
    )

    status: Literal[
        "Pending",
        "In Progress",
        "Completed"
    ] = Field(
        description="Current maintenance status"
    )
