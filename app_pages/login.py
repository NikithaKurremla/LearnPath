

import streamlit as st

def show_login():
    st.title("🔐 Login to LearnPath")
    st.markdown("Welcome back! Please log in to continue your learning journey.")

    with st.form("login_form"):
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")
        submit = st.form_submit_button("Login")

    if submit:
        if username == "admin" and password == "1234":
            st.success(f"Welcome back, {username}! 🎉")
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
        else:
            st.error("Invalid username or password. Please try again.")


# import streamlit as st

# def show_login():
#     # Page title
#     st.title("🔐 Login to LearnPath")

#     # Small introduction
#     st.markdown("Welcome back! Please log in to continue your learning journey.")

#     # Create a form for login
#     with st.form("login_form"):
#         username = st.text_input("Username", key="login_user")
#         password = st.text_input("Password", type="password", key="login_pass")
#         remember_me = st.checkbox("Remember Me")
        
#         # Submit button inside form
#         submit = st.form_submit_button("Login")

#     if submit:
#         # Example check: Replace with database/auth later
#         if username == "admin" and password == "1234":
#             st.success(f"Welcome back, {username}! 🎉")
#             st.session_state["logged_in"] = True
#             st.session_state["username"] = username
#         else:
#             st.error("Invalid username or password. Please try again.")








# import streamlit as st

# # Page title
# st.title("🔐 Login to LearnPath")

# # Small introduction
# st.markdown("Welcome back! Please log in to continue your learning journey.")

# # Create a form for login
# with st.form("login_form"):
#     username = st.text_input("Username")
#     password = st.text_input("Password", type="password")
#     remember_me = st.checkbox("Remember Me")
    
#     # Submit button inside form
#     submit = st.form_submit_button("Login")

# if submit:
#     if username == "admin" and password == "1234":  # Example check
#         st.success(f"Welcome back, {username}! 🎉")
#         st.session_state["logged_in"] = True
#     else:
#         st.error("Invalid username or password. Please try again.")
