
import streamlit as st
import json

from task1.maintenance_agent import process_complaint
from task1.database import (
    initialize_database,
    save_complaint,
    get_all_complaints
)

from task5.gemini_agent import run_maintenance_agent


# Initialize database
initialize_database()


# Page configuration
st.set_page_config(
    page_title="OpsFlo AI Assessment",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 OpsFlo AI - Maintenance Assistant")
st.write("AI Developer Technical Assessment")

st.divider()


# Sidebar task selection
task = st.sidebar.selectbox(
    "Select Assessment Task",
    [
        "Intelligent Maintenance Agent",
        "Structured Tool Calling"
    ]
)


# ==========================================
# TASK 1 - INTELLIGENT MAINTENANCE AGENT
# ==========================================

if task == "Intelligent Maintenance Agent":

    st.header("Task 1 - Intelligent Maintenance Agent")

    st.write(
        "Enter a maintenance complaint to classify the issue, "
        "assign priority and save the result."
    )

    complaint = st.text_area(
        "Enter maintenance complaint",
        placeholder="Example: The motor is overheating and making unusual noise..."
    )

    if st.button("Process Complaint", type="primary"):

        if not complaint.strip():
            st.warning("Please enter a maintenance complaint.")

        else:
            try:
                result = process_complaint(complaint)

                record_id = save_complaint(
                    result["complaint"],
                    result["category"],
                    result["priority"],
                    result["recommendation"]
                )

                st.success("Complaint processed and saved successfully!")

                st.subheader("Maintenance Analysis")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Category", result["category"])

                with col2:
                    st.metric("Priority", result["priority"])

                st.write("**Recommendation:**")
                st.info(result["recommendation"])

                st.write("**Structured JSON Output:**")
                st.json(result)

                st.caption(f"Database Record ID: {record_id}")

            except Exception as error:
                st.error(f"An error occurred: {error}")


    # Complaint history
    st.divider()
    st.subheader("Saved Maintenance Complaints")

    records = get_all_complaints()

    if records:
        for record in records:
            with st.expander(
                f"Record #{record[0]} - {record[2]} | {record[3]}"
            ):
                st.write("**Complaint:**", record[1])
                st.write("**Category:**", record[2])
                st.write("**Priority:**", record[3])
                st.write("**Recommendation:**", record[4])
                st.caption(f"Created at: {record[5]}")

    else:
        st.info("No maintenance complaints saved yet.")


# ==========================================
# TASK 5 - STRUCTURED TOOL CALLING
# ==========================================

else:

    st.header("Task 5 - Structured Tool Calling")

    st.write(
        "Enter a maintenance-related request. Gemini will decide "
        "which Python tool to execute."
    )

    st.info(
        "Available tools: Calculate Downtime, "
        "Estimate Repair Cost, Generate Maintenance Summary."
    )

    user_request = st.text_area(
        "Enter your maintenance request",
        placeholder=(
            "Example: Calculate downtime loss for 5 hours "
            "at 1000 rupees per hour."
        )
    )

    if st.button("Run AI Agent", type="primary"):

        if not user_request.strip():
            st.warning("Please enter a maintenance request.")

        else:

            with st.spinner("Gemini is analysing your request..."):

                result = run_maintenance_agent(user_request)

            if result["success"]:

                st.success("AI request processed successfully!")

                st.subheader("Gemini's Final Response")
                st.write(result["final_response"])

            else:
                st.error("The AI request could not be completed.")
                st.write(result["final_response"])

            # Display tool execution logs
            st.divider()
            st.subheader("Tool Execution Logs")

            if result["tool_logs"]:

                for index, log in enumerate(
                    result["tool_logs"], start=1
                ):

                    with st.expander(
                        f"Tool Execution {index}: {log['model_decision']}",
                        expanded=True
                    ):

                        st.write("**Gemini's Tool Decision:**")
                        st.code(log["model_decision"])

                        st.write("**Tool Arguments:**")
                        st.json(log["tool_arguments"])

                        st.write("**Tool Execution Result:**")
                        st.json(log["tool_result"])

            else:
                st.info("No tools were executed for this request.")

            # Complete response
            st.divider()
            st.subheader("Complete Structured Output")
            st.json(result)


st.divider()

st.caption("OpsFlo AI Developer Technical Assessment")
