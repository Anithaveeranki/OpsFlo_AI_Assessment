# Design Decisions – OpsFlo AI Maintenance Assistant

1. Assumptions Made

- Maintenance complaints are provided as natural-language text by users.
- Task 1 uses predefined keywords to identify Electrical, Mechanical, Sensor, or Unknown issues.
- Priority levels (Low, Medium, High) are assigned using predefined rules.
- SQLite is sufficient for storing maintenance requests in this assessment.
- Task 5 uses Google Gemini function calling to select the appropriate maintenance tool.
- Tool arguments must satisfy the defined Pydantic schemas before execution.
- Repair costs and downtime losses are calculated using the values provided by the user.

2. Trade-offs Considered

- **Rule-based classification:** Used for Task 1 because it is simple, fast, predictable, and does not require an additional LLM API call. However, it may not correctly understand complaints that use unfamiliar wording.
- **SQLite database:** Selected because it is lightweight and easy to integrate with Python. A production application may require a more scalable database.
- **Gemini function calling:** Used in Task 5 to allow the model to select tools based on user requests rather than relying entirely on manually selected functions.
- **Pydantic validation:** Used to validate tool arguments before execution and prevent invalid inputs from reaching the Python functions.
- **Streamlit:** Selected to build and demonstrate the application quickly without developing a separate frontend.

 3. Improvements for Production

- Replace rule-based complaint classification with an LLM-based or trained classification model.
- Improve priority assignment using equipment criticality, failure history, and operational impact.
- Use PostgreSQL or another production database instead of local SQLite.
- Add authentication and role-based access for maintenance staff and administrators.
- Add stronger logging, monitoring, exception handling, and automated tests.
- Deploy the backend and database using reliable production infrastructure.
- Add human review for critical maintenance decisions.
- Improve tool execution security and validate all external inputs.

## 4. Conclusion

The project demonstrates natural-language maintenance complaint processing, database storage, structured LLM tool calling, schema validation, and programmatic execution of Python functions. The implementation focuses on simplicity, clarity, and demonstrating the required assessment concepts.
