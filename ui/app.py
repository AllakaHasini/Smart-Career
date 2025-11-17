import streamlit as st
import sys
import os

# ---------------------------------------------------
# FIX IMPORT PATH (so Python can find recommender.py)
# ---------------------------------------------------
current_dir = os.path.dirname(os.path.abspath(__file__))     # place1/ui
parent_dir = os.path.dirname(current_dir)                    # place1
app_dir = os.path.join(parent_dir, "app")                    # place1/app

sys.path.append(app_dir)

from recommender import load_locations, recommend_places

# Correct CSV path (based on your actual folder structure)
csv_path = os.path.join(parent_dir, "data", "courses.csv")

# Debug output
st.write("DEBUG — Does CSV exist? →", os.path.exists(csv_path))
st.write("DEBUG — CSV Path →", csv_path)

# Load data
locations = load_locations(csv_path)

# ---------------------------------------------------
# STREAMLIT UI
# ---------------------------------------------------
st.title("Course Recommender System")

user_input = st.text_input("Describe what you want to learn:")

if st.button("Recommend"):
    if not user_input.strip():
        st.warning("Please enter something!")
    else:
        results = recommend_places(user_input, locations)
        for name, desc, score in results:
            st.subheader(name)
            st.write(desc)
            st.write(f"Score: {score:.4f}")
            st.markdown("---")
