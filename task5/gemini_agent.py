
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from task5.tool_executor import execute_tool


# Load the API key from the project's root .env file
BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check the .env file."
    )

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# Declare the three tools that Gemini can choose
tool_declarations = [
    types.FunctionDeclaration(
        name="calculate_downtime",
        description="Calculate financial loss caused by equipment downtime.",
        parameters_json_schema={
            "type": "object",
            "properties": {
                "hours": {
                    "type": "number",
                    "description": "Number of downtime hours"
                },
                "cost_per_hour": {
                    "type": "number",
                    "description": "Financial loss per downtime hour"
                }
            },
            "required": ["hours", "cost_per_hour"]
        }
    ),

    types.FunctionDeclaration(
        name="estimate_repair_cost",
        description="Estimate total equipment repair cost.",
        parameters_json_schema={
            "type": "object",
            "properties": {
                "labor_hours": {
                    "type": "number",
                    "description": "Number of labor hours"
                },
                "hourly_rate": {
                    "type": "number",
                    "description": "Cost per labor hour"
                },
                "parts_cost": {
                    "type": "number",
                    "description": "Total cost of replacement parts"
                }
            },
            "required": [
                "labor_hours",
                "hourly_rate",
                "parts_cost"
            ]
        }
    ),

    types.FunctionDeclaration(
        name="generate_summary",
        description="Generate a structured maintenance activity summary.",
        parameters_json_schema={
            "type": "object",
            "properties": {
                "equipment": {
                    "type": "string"
                },
                "issue": {
                    "type": "string"
                },
                "action_taken": {
                    "type": "string"
                },
                "status": {
                    "type": "string",
                    "enum": ["Pending", "In Progress", "Completed"]
                }
            },
            "required": [
                "equipment",
                "issue",
                "action_taken",
                "status"
            ]
        }
    )
]

maintenance_tools = types.Tool(
    function_declarations=tool_declarations
)


def run_maintenance_agent(user_request):
    """Ask Gemini to select and execute maintenance tools."""

    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_request)]
        )
    ]

    logs = []

    try:
        for _ in range(5):

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "You are an industrial maintenance assistant. "
                        "Use the available tools whenever the user's "
                        "request requires a calculation or maintenance "
                        "summary. Never invent tool results. "
                        "After receiving tool results, explain them clearly."
                    ),
                    tools=[maintenance_tools],
                    temperature=0
                )
            )

            function_calls = response.function_calls

            # No more tool calls: return Gemini's final answer
            if not function_calls:
                return {
                    "success": True,
                    "final_response": response.text or
                    "No text response was returned.",
                    "tool_logs": logs
                }

            # Keep Gemini's tool-call decision in the conversation
            contents.append(response.candidates[0].content)

            function_response_parts = []

            for function_call in function_calls:

                tool_name = function_call.name
                arguments = dict(function_call.args or {})

                # Execute only registered tools.
                # Pydantic validation happens inside execute_tool().
                result = execute_tool(tool_name, arguments)

                logs.append({
                    "model_decision": tool_name,
                    "tool_arguments": arguments,
                    "tool_result": result
                })

                function_response_parts.append(
                    types.Part.from_function_response(
                        name=tool_name,
                        response={"result": result}
                    )
                )

            # Send the executed results back to Gemini
            contents.append(
    types.Content(
        role="user",
        parts=function_response_parts
    )
)

        return {
            "success": False,
            "final_response": (
                "The maximum number of tool-calling rounds was reached."
            ),
            "tool_logs": logs
        }

    except Exception as error:
        return {
            "success": False,
            "final_response": str(error),''
            "tool_logs": logs
        }
