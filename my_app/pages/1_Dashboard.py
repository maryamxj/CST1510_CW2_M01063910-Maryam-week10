import streamlit as st
import pandas as pd
import numpy as np
from app.data.db import connect_database
from app.data.incidents import (
    insert_incident,
    get_all_incidents,
    update_incident_status,
    delete_incident,
    get_incidents_by_type_count,
    get_high_severity_by_status,
    get_incident_types_with_many_cases
)
from app.data.tickets import (
    insert_ticket,
    get_all_tickets,
    update_ticket_status,
    delete_ticket
)

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

# Ensure state keys exist (in case user opens this page first)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# Guard: if not logged in, send user back
if not st.session_state.logged_in:
    st.error("You must be logged in to view the dashboard.")
    if st.button("Go to login page"):
        st.switch_page("Home.py")   # back to the first page
    st.stop()


# If logged in, show dashboard content
st.title("📊 Dashboard")
st.success(f"Hello, **{st.session_state.username}**! You are logged in.")

tab_incidents, tab_tickets, tab_datasets = st.tabs(
    ["Cyber Incidents", "IT Tickets", "Datasets"]
)
# Cyber Incidents
with tab_incidents:
    st.header("Cyber Incidents")
    try:
        df = pd.read_csv("my_app/DATA/cyber_incidents.csv")
        st.dataframe(df)
    except Exception as e:
        st.error(f"Could not load file: {e}")

# IT Tickets
with tab_tickets:
    st.header("IT Tickets")
    try:
        df = pd.read_csv("my_app/DATA/it_tickets.csv")
        st.dataframe(df)
    except Exception as e:
        st.error(f"Could not load file: {e}")

# Datasets Metadata + Users
with tab_datasets:
    st.header("Datasets Metadata")
    try:
        df = pd.read_csv("my_app/DATA/datasets_metadata.csv")
        st.dataframe(df)
    except Exception as e:
        st.error(f"Could not load file: {e}")

st.header("Users File")
try:
        users = pd.read_csv("my_app/DATA/users.txt", sep=":", header=None, names=["Username", "Password"])
        st.dataframe(users)
except Exception as e:
        st.error(f"Could not load file: {e}")

# Example dashboard layout
st.caption("This is just demo content replace with your own dashboard.")

# Sidebar 
with st.sidebar:
    st.page_link("Home.py", label="Home")
    st.page_link("pages/1_Dashboard.py", label="Dashboard")
    st.page_link("pages/main_project.py", label="AI Assistant")

with st.sidebar:
    st.header("Filters")
    n_points = st.slider("Number of data points", 10, 200, 50)

# Fake data
data = pd.DataFrame(
    np.random.randn(n_points, 3),
    columns=["A", "B", "C"]
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Line chart")
    st.line_chart(data)

with col2:
    st.subheader("Bar chart")
    st.bar_chart(data)

with st.expander("See raw data"):
    st.dataframe(data)

# Logout button
st.divider()
if st.button("Log out"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.info("You have been logged out.")
    st.switch_page("Home.py")

