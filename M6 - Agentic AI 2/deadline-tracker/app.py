# app.py - the web page. Run with: streamlit run app.py
from datetime import date
import streamlit as st
import tracker
from ai_helper import plan_week

st.title("Deadline Tracker")
items = tracker.load()

with st.form("new", clear_on_submit=True):
    course = st.text_input("Course")
    task = st.text_input("Task")
    due = st.date_input("Due date", min_value=date(2026, 1, 1))
    if st.form_submit_button("Add deadline"):
        try:
            items = tracker.add(items, course, task, due.isoformat())
            tracker.save(items)
            st.success(f"Added: {task}")
        except ValueError as problem:
            st.error(str(problem))

todo = tracker.open_items(items)
st.metric("Open deadlines", len(todo))
st.dataframe([{"Days left": tracker.days_left(item), "Due": item["due"],
               "Course": item["course"], "Task": item["task"]}
              for item in todo], hide_index=True)

hours = st.slider("Hours I can study per day", 1, 8, 2)
if st.button("Plan my week with AI") and todo:
    with st.spinner("Thinking..."):
        for day in plan_week(todo, hours):
            st.write(f"**{day['day']}** - {day['focus']} ({day['hours']} h)")
