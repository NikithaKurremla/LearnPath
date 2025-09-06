import streamlit as st

# Courses and lessons
courses_data = {
    "Python": [
        {"title": "Lesson 1: Introduction to Python", "link": "https://www.youtube.com/watch?v=rfscVS0vtbw"},
        {"title": "Lesson 2: Variables and Data Types", "link": "https://www.youtube.com/watch?v=khKv-8q7YmY"},
        {"title": "Lesson 3: Control Flow (if, for, while)", "link": "https://www.youtube.com/watch?v=6iF8Xb7Z3wQ"},
        {"title": "Lesson 4: Functions in Python", "link": "https://www.youtube.com/watch?v=9Os0o3wzS_I"},
        {"title": "Lesson 5: Lists and Dictionaries", "link": "https://www.youtube.com/watch?v=R-HLU9Fl5ug"}
    ],
    "JavaScript": [
        {"title": "Lesson 1: Introduction to JS", "link": "https://www.youtube.com/watch?v=W6NZfCO5SIk"},
        {"title": "Lesson 2: JS Functions", "link": "https://www.youtube.com/watch?v=PkZNo7MFNFg"}
    ]
}

def show_courses():
    st.title("Courses")

    # Step 1: Select a course
    selected_course = st.selectbox("Select a course to view lessons:", list(courses_data.keys()))

    # Step 2: Display lessons as expanders with video
    st.subheader(f"{selected_course} Lessons")
    lessons = courses_data[selected_course]

    for lesson in lessons:
        with st.expander(lesson["title"]):
            st.video(lesson["link"])  # Embed the YouTube video directly









# import streamlit as st

# # Dictionary of courses and their lessons
# courses_data = {
#     "Python": [
#         {"title": "Lesson 1: Introduction to Python", "link": "https://www.youtube.com/watch?v=rfscVS0vtbw"},
#         {"title": "Lesson 2: Variables and Data Types", "link": "https://www.youtube.com/watch?v=khKv-8q7YmY"},
#         {"title": "Lesson 3: Control Flow (if, for, while)", "link": "https://www.youtube.com/watch?v=6iF8Xb7Z3wQ"},
#         {"title": "Lesson 4: Functions in Python", "link": "https://www.youtube.com/watch?v=9Os0o3wzS_I"},
#         {"title": "Lesson 5: Lists and Dictionaries", "link": "https://www.youtube.com/watch?v=R-HLU9Fl5ug"}
#     ],
#     "JavaScript": [
#         {"title": "Lesson 1: Introduction to JS", "link": "https://www.youtube.com/watch?v=W6NZfCO5SIk"},
#         {"title": "Lesson 2: JS Functions", "link": "https://www.youtube.com/watch?v=PkZNo7MFNFg"}
#     ]
# }

# def show_courses():
#     st.title("Courses")

#     # Step 1: Let user select a course
#     course_names = list(courses_data.keys())
#     selected_course = st.selectbox("Select a course to view lessons:", course_names)

#     # Step 2: Display lessons for the selected course
#     st.subheader(f"{selected_course} Lessons")
#     lessons = courses_data[selected_course]
#     for lesson in lessons:
#         st.markdown(f"- [{lesson['title']}]({lesson['link']})")




















# import streamlit as st

# # List of courses with title and YouTube link
# courses = [
#     {"title": "Python for Beginners", "link": "https://www.youtube.com/watch?v=rfscVS0vtbw"},
#     {"title": "Learn JavaScript", "link": "https://www.youtube.com/watch?v=W6NZfCO5SIk"},
#     {"title": "Data Science Crash Course", "link": "https://www.youtube.com/watch?v=ua-CiDNNj30"},
#     {"title": "Machine Learning Basics", "link": "https://www.youtube.com/watch?v=Gv9_4yMHFhI"}
# ]

# st.title("Available Courses")

# # Display each course
# for course in courses:
#     st.subheader(course["title"])
#     st.video(course["link"])
#     st.markdown(f"[Watch on YouTube]({course['link']})")
