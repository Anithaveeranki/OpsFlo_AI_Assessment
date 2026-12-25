
from task5.tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

from task5.schemas import (
    CalculateDowntimeInput,
    EstimateRepairCostInput,
    GenerateSummaryInput
)

# Register available tools
TOOL_REGISTRY = {
    "calculate_downtime": {
        "schema": CalculateDowntimeInput,
        "function": calculate_downtime
    },
    "estimate_repair_cost": {
        "schema": EstimateRepairCostInput,
        "function": estimate_repair_cost
    },
    "generate_summary": {
        "schema": GenerateSummaryInput,
        "function": generate_summary
    }
}


def execute_tool(tool_name, arguments):
    """
    Validate arguments and execute the requested tool.
    """

    if tool_name not in TOOL_REGISTRY:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}"
        }

    try:
        tool = TOOL_REGISTRY[tool_name]

        # Validate input arguments
        validated_input = tool["schema"].model_validate(arguments)

        # Execute the Python function
        result = tool["function"](**validated_input.model_dump())

        return {
            "success": True,
            "tool_name": tool_name,
            "arguments": validated_input.model_dump(),
            "result": result
        }

    except Exception as error:
        return {
            "success": False,
            "tool_name": tool_name,
            "error": str(error)
        }
