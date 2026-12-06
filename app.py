import json
from pathlib import Path
import streamlit as st
from engine import plan, next_action, learning_action

st.set_page_config(page_title="momentum-ai", layout="wide")
st.title("momentum-ai")
st.caption("v0.1 · local rule-based prototype")
st.info("Schedules explicit tasks against daily capacity and demonstrates bounded follow-up and quiz-result adaptation rules. The user supplies tasks, status and quiz results. It does not yet generate curricula, deliver notifications, persist progress, fetch research, create quizzes or render videos.")
raw = st.text_area("Edit the example input (JSON)", (Path(__file__).parent/"examples"/"sample.json").read_text(encoding="utf-8"), height=360)
if st.button("Evaluate"):
    try:
        data = json.loads(raw)
        result = {'plan':plan(data['goal'], data['start'], data['days'], data['daily_minutes'], data['tasks']), 'check_in_action':next_action(data['status'],data['attempts']), 'learning_action':learning_action(data['correct'],data['total'])}
        st.session_state["result"] = result
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        st.session_state.pop("result", None)
        st.error(f"Invalid input: {exc}")
if "result" in st.session_state:
    st.json(st.session_state["result"])
    st.download_button("Download result", json.dumps(st.session_state["result"],indent=2),"result.json","application/json")
