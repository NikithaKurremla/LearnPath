

import streamlit as st

def show_signup():
    st.title("📝 Sign Up for LearnPath")
    st.markdown("Create a new account.")

    with st.form("signup_form"):
        username = st.text_input("Username", key="signup_user")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submit = st.form_submit_button("Register")

    if submit:
        if password != confirm_password:
            st.error("Passwords do not match!")
        else:
            st.success(f"Account created for {username}!")







# # import streamlit as st

# # # Page title
# # st.title("📝 Sign Up for LearnPath")

# # # Small introduction
# # st.markdown("Create a new account to start your learning journey.")

# # # Signup form
# # with st.form("signup_form"):
# #     username = st.text_input("Username")
# #     email = st.text_input("Email")
# #     password = st.text_input("Password", type="password")
# #     confirm_password = st.text_input("Confirm Password", type="password")
    
# #     # Submit button inside form
# #     submit = st.form_submit_button("Sign Up")

# # if submit:
# #     # Simple validation
# #     if not username or not email or not password or not confirm_password:
# #         st.warning("Please fill in all fields.")
# #     elif password != confirm_password:
# #         st.error("Passwords do not match!")
# #     else:
# #         # Here you would normally save the user info to a database
# #         st.success(f"Account created successfully for {username}! 🎉")
# #         st.info("You can now log in using your credentials.")
