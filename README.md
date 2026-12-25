# OpsFlo AI – Maintenance Assistant

A maintenance assistant application built using Python, Streamlit, and Google Gemini API. It helps process equipment complaints and perform maintenance-related calculations using structured tool calling.

## Features

### Task 1 – Intelligent Maintenance Agent
- Accepts maintenance complaints in natural language.
- Classifies complaints into Electrical, Mechanical, Sensor, or Unknown.
- Assigns Low, Medium, or High priority.
- Generates maintenance recommendations.
- Stores complaint records in an SQLite database.
- Displays previous complaint history.

Note: The current classification and priority assignment use rule-based logic.

### Task 5 – Structured Tool Calling
Uses Google Gemini function calling to select and execute maintenance tools.

Available tools:
1. `calculate_downtime` – Calculates financial loss due to equipment downtime.
2. `estimate_repair_cost` – Calculates labor and total repair costs.
3. `generate_summary` – Generates structured maintenance summaries.

Additional capabilities:
- Structured tool arguments.
- Pydantic input validation.
- Programmatic tool execution.
- Displays model decisions, tool arguments, and execution results.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Pydantic
- SQLite
- python-dotenv

## Project Structure

```text
OpsFlo_AI_Assessment/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── task1/
│   ├── maintenance_agent.py
│   └── database.py
├── task5/
│   ├── tools.py
│   ├── tool_executor.py
│   ├── schemas.py
│   └── gemini_agent.py
├── sample_data/
│   └── sample_inputs.json
└── docs/
    └── design_decisions.md