import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from agents.monitor_agent import MonitorAgent
from agents.diagnose_agent import DiagnoseAgent
from agents.remediate_agent import RemediateAgent

st.set_page_config(page_title="Self-Healing AI System", layout="wide")
st.title("🛠 Self-Healing AI System")
st.write("Simulated demo: Detecting & healing failures automatically.")

monitor = MonitorAgent()
diagnose = DiagnoseAgent()
remediate = RemediateAgent()

# Get simulated logs
log = st.text_area("System Log", monitor.get_logs())

if st.button("Analyze & Heal"):
    issue = diagnose.analyze(log)
    result = remediate.remediate(issue)
    st.success(f"Diagnosis: {issue}")
    st.info(f"Action Taken: {result}")
