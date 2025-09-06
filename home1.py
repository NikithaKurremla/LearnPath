import streamlit as st
from streamlit_option_menu import option_menu
from app_pages import login, signup, dashboard, courses

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "home"
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --- Sidebar Navbar ---
with st.sidebar:
    selected = option_menu(
        menu_title=" Navigation",   # Title for sidebar
        options=["Home", "Courses", "Dashboard", "Login", "Signup"],  # Menu items
        icons=["house", "book", "bar-chart", "box-arrow-in-right", "person-plus"],  # Icons
        menu_icon="cast",  
        default_index=["Home", "Courses", "Dashboard", "Login", "Signup"].index(
            st.session_state.page.capitalize()
        ),
        orientation="vertical"
    )

# Sync page with sidebar selection
st.session_state.page = selected.lower()

# --- Home Page ---
if st.session_state.page == "home":
    st.title("Welcome to LearnPath 🎓")
    st.markdown("Your AI-powered learning companion...")


# ✅ About LearnPath Section
    st.subheader("📖 About LearnPath")
    st.write("""
    LearnPath is an **AI-powered learning platform** designed to provide
    personalized education for students and professionals.  
    It adapts to your pace, tracks your progress, and suggests smart
    recommendations to make learning **easier, smarter, and more engaging**.
    """)



 # ✅ About Courses Section
    st.subheader("📚 About Courses")
    st.write("""
    Our **Courses section** covers a wide range of subjects like **Technology, 
    Business, AI, and Communication**.  
    Each course comes with structured lessons, quizzes, and hands-on projects 
    to help you build skills step by step.
    """)


# ✅ Popular Courses Section
    st.markdown("### 🔥 Popular Courses")
    colA, colB, colC = st.columns(3)

    with colA:
        # st.image("images/python.png", use_column_width=True)
        st.image("images/python2.png")
        st.caption("**Python for Beginners** – Learn programming basics with hands-on projects.")
    with colB:
        # st.image("images/ml.png", use_column_width=True)
        st.image("images/ml2.png")
        st.caption("**Machine Learning** – Explore AI algorithms and data-driven solutions.")
    with colC:
        # st.image("images/ai.png", use_column_width=True)
        st.image("images/java.png")
        st.caption("**Java for Beginners** – Learn programming basics with hands-on projects.")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Login"):
            st.session_state.page = "login"
    with col2:
        if st.button("Sign Up"):
            st.session_state.page = "signup"
    with col3:
        if st.session_state.logged_in:
            if st.button("Dashboard"):
                st.session_state.page = "dashboard"

# --- Login Page ---
elif st.session_state.page == "login":
    login.show_login()

# --- Sign Up Page ---
elif st.session_state.page == "signup":
    signup.show_signup()

# --- Dashboard Page ---
elif st.session_state.page == "dashboard":
    dashboard.show_dashboard()

# --- Courses Page ---
elif st.session_state.page == "courses":
    courses.show_courses()











# import streamlit as st
# from streamlit_option_menu import option_menu
# from app_pages import login, signup, dashboard, courses

# # Initialize session state
# if "page" not in st.session_state:
#     st.session_state.page = "home"
# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False

# # --- Sidebar Navbar ---
# with st.sidebar:
#     selected = option_menu(
#         menu_title="📌 Navigation",   # Title for sidebar
#         options=["Home", "Courses", "Dashboard", "Login", "Signup"],  # Menu items
#         icons=["house", "book", "bar-chart", "box-arrow-in-right", "person-plus"],  # Icons
#         menu_icon="cast",  
#         default_index=0,  # Start at Home
#         orientation="vertical"
#     )

# st.session_state.page = selected.lower()



# # Page navigation functions
# def go_to_login():
#     st.session_state.page = "login"

# def go_to_signup():
#     st.session_state.page = "signup"

# def go_to_dashboard():
#     st.session_state.page = "dashboard"

# def go_to_courses():
#     st.session_state.page = "courses"

# # --- Home Page ---
# if st.session_state.page == "home":
#     st.title("Welcome to LearnPath 🎓")
#     st.markdown("Your AI-powered learning companion...")

#     col1, col2, col3 = st.columns(3)
#     with col1:
#         if st.button("Login"):
#             go_to_login()
#     with col2:
#         if st.button("Sign Up"):
#             go_to_signup()
#     with col3:
#         if st.session_state.logged_in:
#             if st.button("Dashboard"):
#                 go_to_dashboard()

# # --- Login Page ---
# elif st.session_state.page == "login":
#     login.show_login()
#     if st.button("Back to Home"):
#         st.session_state.page = "home"

# # --- Sign Up Page ---
# elif st.session_state.page == "signup":
#     signup.show_signup()
#     if st.button("Back to Home"):
#         st.session_state.page = "home"

# # --- Dashboard Page ---
# elif st.session_state.page == "dashboard":
#     dashboard.show_dashboard()
#     if st.button("Back to Home"):
#         st.session_state.page = "home"

# # --- Courses Page ---
# elif st.session_state.page == "courses":
#     courses.show_courses()
#     if st.button("Back to Home"):
#         st.session_state.page = "home"


# # import streamlit as st
# # from app_pages import login, signup

# # # Initialize session state
# # if "page" not in st.session_state:
# #     st.session_state.page = "home"

# # # Functions to switch pages
# # def go_to_login():
# #     st.session_state.page = "login"

# # def go_to_signup():
# #     st.session_state.page = "signup"

# # # --- Home Page ---
# # if st.session_state.page == "home":
# #     st.title("Welcome to LearnPath 🎓")
# #     st.markdown("Your AI-powered learning companion...")

# #     col1, col2 = st.columns(2)
# #     with col1:
# #         if st.button("Login", key="login_btn"):
# #             go_to_login()
# #     with col2:
# #         if st.button("Sign Up", key="signup_btn"):
# #             go_to_signup()

# # # --- Login Page ---
# # elif st.session_state.page == "login":
# #     login.show_login()
# #     if st.button("Back to Home", key="back_home_login"):
# #         st.session_state.page = "home"

# # # --- Sign Up Page ---
# # elif st.session_state.page == "signup":
# #     signup.show_signup()
# #     if st.button("Back to Home", key="back_home_signup"):
# #         st.session_state.page = "home"






