# app_crewai_multi.py
# ----------------------------------------------
# AI-Powered HR Multi-Agent Assistant (CrewAI + LiteLLM)
# Multi-Agent System + Streamlit + Charts
# ----------------------------------------------

import os
from dotenv import load_dotenv
import streamlit as st

# CrewAI & LiteLLM imports
from crewai import Agent, Task, Crew

# -------- Load API key from .env ----------
load_dotenv()

# Create multi-agents
policy_agent = Agent(
    role="HR Policy Expert",
    goal="Provide accurate and up-to-date information on company HR policies.",
    backstory="You are an expert in HR policies with years of experience in various industries.",
    llm="groq/llama-3.3-70b-versatile"
)
leave_agent = Agent(
    role="Leave & Attendance Advisor",
    goal="Advise on leave policies, attendance tracking, and related HR matters.",
    backstory="You specialize in leave management and attendance systems, helping employees navigate their time off.",
    llm="groq/llama-3.3-70b-versatile"
)
email_agent = Agent(
    role="Email Draft Assistant",
    goal="Draft professional emails for HR-related communications.",
    backstory="You are skilled in crafting clear, concise, and professional emails for various HR scenarios.",
    llm="groq/llama-3.3-70b-versatile"
)

# ----------------- Streamlit UI -----------------
st.set_page_config(page_title="🤖 Intelligent HR Assistant", page_icon="👔", layout="wide")
st.title("🤖 Intelligent HR Support System (Multi-Agent AI)")
st.subheader("AI-Powered HR Assistant for Policies, Leave & Email Drafts")
st.write("Interactive Streamlit UI with CrewAI Multi-Agent Architecture")

# User Inputs
user_query = st.text_area("✍️ Enter your HR question / requirement:", height=150)

agent_choice = st.selectbox(
    "🧠 Select Agent:",
    ["HR Policy Expert", "Leave & Attendance Advisor", "Email Draft Assistant"],
)

# ----------------- Generate AI Response -----------------
if st.button("Ask Selected Agent"):
    if not user_query.strip():
        st.warning("Please type a question first.")
    else:
        # Map selected agent
        selected_agent = {
            "HR Policy Expert": policy_agent,
            "Leave & Attendance Advisor": leave_agent,
            "Email Draft Assistant": email_agent
        }[agent_choice]

        # Create a task for the selected agent
        task = Task(
            description=user_query,
            agent=selected_agent,
            expected_output="A helpful response to the HR query."
        )

        # Create a crew with the agent and task
        crew = Crew(
            agents=[selected_agent],
            tasks=[task]
        )

        # Run the crew to get the response
        try:
            result = crew.kickoff()
            st.subheader("📩 Agent Response:")
            st.write(result)
        except Exception as e:
            st.error(f"⚠️ Error generating AI response: {e}")
