# import streamlit as st
# from backend.analytics import get_user_points, get_user_stats  # optional

# def show():
#     st.header("Dashboard")
#     if 'username' not in st.session_state:
#         st.warning("Please log in to view your dashboard.")
#         return

#     username = st.session_state['username']
#     points = get_user_points(username)
#     st.subheader(f"Hello, {username} 👋")
#     st.metric("Points", points)
#     # optional more analytics
#     try:
#         stats = get_user_stats(username)
#         st.write("Progress summary:")
#         st.json(stats)
#     except Exception:
#         st.info("No additional stats available yet.")
