from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS

courses = [
    {
        "id": 1,
        "title": "Python Programming",
        "description": "Learn Python from basics to advanced, including OOP and data structures.",
        "link": "https://www.learnpython.org/",
        "youtube_url": "https://www.youtube.com/watch?v=rfscVS0vtbw",  # Course video
        "modules": [
            {
                "module_id": 1,
                "title": "Introduction to Python",
                "topics": ["Overview", "Setup", "Hello World"],
                "youtube_url": "https://www.youtube.com/watch?v=YYXdXT2l-Gg"
            },
            {
                "module_id": 2,
                "title": "Basics of Python",
                "topics": ["Variables", "Operators", "Conditionals", "Loops"],
                "youtube_url": "https://www.youtube.com/watch?v=kjBOesZCoqc"
            },
            {
                "module_id": 3,
                "title": "Functions and Modules",
                "topics": ["Defining Functions", "Arguments", "Using Modules"],
                "youtube_url": "https://www.youtube.com/watch?v=9Os0o3wzS_I"
            },
        ]
    },
    {
        "id": 2,
        "title": "AI & Machine Learning",
        "description": "Understand AI concepts and learn to build ML models using Python.",
        "link": "https://www.coursera.org/learn/machine-learning",
        "youtube_url": "https://www.youtube.com/watch?v=GwIo3gDZCVQ",
        "modules": [
            {
                "module_id": 1,
                "title": "Introduction to AI",
                "topics": ["History", "Applications", "AI vs ML"],
                "youtube_url": "https://www.youtube.com/watch?v=JMUxmLyrhSk"
            },
            {
                "module_id": 2,
                "title": "Machine Learning Basics",
                "topics": ["Supervised", "Unsupervised", "Regression", "Classification"],
                "youtube_url": "https://www.youtube.com/watch?v=ukzFI9rgwfU"
            },
        ]
    }
]

@app.route("/courses", methods=["GET"])
def get_courses():
    return jsonify(courses)

@app.route("/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    course = next((c for c in courses if c["id"] == course_id), None)
    if course:
        return jsonify(course)
    else:
        return jsonify({"error": "Course not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5000)
