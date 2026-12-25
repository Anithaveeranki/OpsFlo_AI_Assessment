# OpsFlo AI – Maintenance Assistant

A maintenance assistant application built using Python, Streamlit, and Google Gemini API. It processes industrial equipment complaints, classifies maintenance issues, stores results in a database, and performs maintenance-related calculations using structured tool calling.

## Features

 Task 1 – Intelligent Maintenance Agent

- Accepts maintenance complaints in natural language.
- Classifies complaints into Electrical, Mechanical, Sensor, or Unknown.
- Assigns Low, Medium, or High priority.
- Generates maintenance recommendations.
- Stores complaint records in an SQLite database.
- Displays previously saved maintenance complaint history.

**Note:** The current classification and priority assignment use rule-based logic.

 Task 5 – Structured Tool Calling

Uses Google Gemini function calling to select and execute maintenance tools.

Available tools:

1. `calculate_downtime` – Calculates financial loss due to equipment downtime.
2. `estimate_repair_cost` – Calculates labor and total repair costs.
3. `generate_summary` – Generates structured maintenance summaries.

Additional capabilities:

- Structured tool arguments.
- Pydantic input validation.
- Programmatic Python tool execution.
- Displays model decisions, tool arguments, and execution results.
- Returns a final response after tool execution.

 Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Pydantic
- SQLite
- python-dotenv

 Project Structure

```text
OpsFlo_AI_Assessment/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── task1/
│   ├── maintenance_agent.py
│   └── database.py
│
├── task5/
│   ├── tools.py
│   ├── tool_executor.py
│   ├── schemas.py
│   └── gemini_agent.py
│
├── sample_data/
│   └── sample_inputs.json
│
└── docs/
    └── design_decisions.md
```

 Installation and Setup

 1. Clone the Repository

```bash
git clone https://github.com/Anithaveeranki/OpsFlo_AI_Assessment.git
cd OpsFlo_AI_Assessment
```

 2. Create a Virtual Environment

For Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

 3. Install Dependencies

```bash
pip install -r requirements.txt
```

 4. Configure the Gemini API Key

Create a `.env` file in the root directory of the project.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual API key.

**Security:** Never upload your `.env` file or expose your API key on GitHub.

 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Sample Inputs and Outputs

### Task 1 – Intelligent Maintenance Agent

**Sample Input:**

```text
The water pump is making unusual noise and overheating during operation.
```

**Sample Output:**

```json
{
  "complaint": "The water pump is making unusual noise and overheating during operation.",
  "category": "Mechanical",
  "priority": "Medium",
  "recommendation": "Inspect the mechanical components for wear or damage."
}
```

The result is also stored in the SQLite database.

 Task 5 – Structured Tool Calling

 Example 1: Calculate Downtime

**Input:**

```text
Calculate downtime loss for 5 hours at 1000 rupees per hour.
```

**Expected Tool:** `calculate_downtime`

**Expected Result:**

```json
{
  "downtime_hours": 5,
  "cost_per_hour": 1000,
  "total_downtime_loss": 5000
}
```

 Example 2: Estimate Repair Cost

**Input:**

```text
Estimate the repair cost for 3 labor hours at 500 rupees per hour, with parts costing 2000 rupees.
```

**Expected Tool:** `estimate_repair_cost`

**Expected Result:**

```json
{
  "labor_hours": 3,
  "hourly_rate": 500,
  "labor_cost": 1500,
  "parts_cost": 2000,
  "total_repair_cost": 3500
}
```

 Example 3: Generate Maintenance Summary

**Input:**

```text
Generate a maintenance summary for Water Pump. The issue is unusual vibration. The bearing was inspected. The current status is In Progress.
```

**Expected Tool:** `generate_summary`

**Expected Result:**

```json
{
  "equipment": "Water Pump",
  "issue": "Unusual vibration",
  "action_taken": "The bearing was inspected.",
  "status": "In Progress",
  "summary": "Water Pump experienced Unusual vibration. Action taken: The bearing was inspected. Current status: In Progress."
}
```

## Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:**

https://opsflo-maintenance-assistant.streamlit.app/

**GitHub Repository:**

https://github.com/Anithaveeranki/OpsFlo_AI_Assessment

The deployed application uses Streamlit Cloud secrets for Gemini API key configuration.

## Documentation

Refer to `docs/design_decisions.md` for:

- Assumptions made.
- Trade-offs considered.
- Potential production improvements.

## Conclusion

This project demonstrates maintenance complaint processing, issue classification, priority assignment, SQL database storage, structured LLM tool calling, schema validation, and programmatic execution of Python functions using Streamlit and Google Gemini.
