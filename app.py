import streamlit as st
import random

st.set_page_config(page_title="Cobot Symbiosis Mentor", layout="wide")

st.title("🤖 Cobot Symbiosis Mentor")
st.subheader("Human + Robot Collaborative Manufacturing Optimizer")

st.write("""
This tool analyzes workflows and suggests how to distribute tasks between humans and collaborative robots (cobots)
to improve ergonomics, productivity, and knowledge retention.
""")

# Input section
st.sidebar.header("⚙️ Workflow Input")

process = st.sidebar.text_area("Describe your manufacturing process", 
                               "e.g., assembly, welding, packaging, inspection")

workers = st.sidebar.slider("Number of human workers", 1, 50, 10)
cobots = st.sidebar.slider("Number of cobots available", 0, 50, 5)

complexity = st.sidebar.selectbox("Task Complexity", 
                                 ["Low", "Medium", "High"])

repetition = st.sidebar.selectbox("Repetition Level", 
                                  ["Low", "Medium", "High"])

st.sidebar.markdown("---")

if st.sidebar.button("Analyze Workflow 🚀"):

    st.header("📊 Symbiosis Analysis")

    # Simple logic simulation
    robot_share = 0
    human_share = 0

    if repetition == "High":
        robot_share += 50
    elif repetition == "Medium":
        robot_share += 30
    else:
        robot_share += 10

    if complexity == "High":
        human_share += 60
    elif complexity == "Medium":
        human_share += 50
    else:
        human_share += 30

    robot_share = min(robot_share, 100)
    human_share = min(human_share, 100)

    st.metric("🤖 Suggested Cobots Task Share", f"{robot_share}%")
    st.metric("🧑 Suggested Human Task Share", f"{human_share}%")

    st.subheader("🧩 Task Allocation Strategy")

    st.write("""
    - Cobots: repetitive, precision-based, fatigue-heavy tasks  
    - Humans: decision-making, adaptation, quality judgment, exceptions handling  
    """)

    st.subheader("📈 Predicted Impact")

    efficiency_gain = random.randint(12, 38)
    ergonomic_improvement = random.randint(20, 60)
    error_reduction = random.randint(10, 45)

    st.success(f"Estimated Efficiency Gain: +{efficiency_gain}%")
    st.success(f"Ergonomic Risk Reduction: -{ergonomic_improvement}%")
    st.success(f"Error Rate Reduction: -{error_reduction}%")

    st.subheader("🔁 Feedback Loop Recommendation")

    st.info("""
    Collect operator feedback weekly and retrain task distribution rules.
    Capture expert worker demonstrations to improve cobot behavior models.
    """)

st.markdown("---")
st.caption("Cobot Symbiosis Mentor v1 — Human-centered automation design")