# app.py
# Personal Portfolio Website using Flask
# Author: Manish Kumar Yadav
# Description: Final project website showcasing profile, passion, and data science journey

from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manish Kumar Yadav | Data Science Portfolio</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(120deg, #0f2027, #203a43, #2c5364);
            color: #ffffff;
        }
        header {
            text-align: center;
            padding: 80px 20px;
        }
        header h1 {
            font-size: 3em;
            margin-bottom: 10px;
        }
        header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        section {
            max-width: 900px;
            margin: auto;
            padding: 50px 20px;
        }
        .card {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        h2 {
            color: #00e6e6;
        }
        footer {
            text-align: center;
            padding: 20px;
            background: rgba(0,0,0,0.4);
            font-size: 0.9em;
        }
        .highlight {
            color: #00ffcc;
            font-weight: bold;
        }
    </style>
</head>
<body>

<header>
    <h1>Manish Kumar Yadav</h1>
    <p>Data Science Student | Problem Solver | Lifelong Learner</p>
</header>

<section>
    <div class="card">
        <h2>About Me</h2>
        <p>
            Hello! My name is <span class="highlight">Manish Kumar Yadav</span>. I am a passionate 
            <span class="highlight">Data Science student</span> with a strong interest in turning data 
            into meaningful insights. I enjoy working with data, understanding patterns, and building 
            solutions that can make real-world impact.
        </p>
    </div>

    <div class="card">
        <h2>My Passion</h2>
        <p>
            My passion lies in <span class="highlight">data analysis, machine learning, and problem-solving</span>. 
            I love exploring datasets, visualizing trends, and using Python to create intelligent systems. 
            I am always curious about how data can be used to support better decisions in education, business, 
            and technology.
        </p>
    </div>

    <div class="card">
        <h2>Final Project</h2>
        <p>
            This website is my <span class="highlight">final project</span>. It represents my learning journey, 
            creativity, and technical skills. The site is built using <span class="highlight">Python (Flask)</span>, 
            demonstrating how backend logic and frontend design can work together to create a modern web experience.
        </p>
    </div>

    <div class="card">
        <h2>Future Goals</h2>
        <p>
            My goal is to become a skilled <span class="highlight">Data Scientist</span> who can solve complex 
            problems using data-driven approaches. I aim to work on impactful projects, continue learning advanced 
            analytics, and contribute to innovative technology solutions.
        </p>
    </div>
</section>

<footer>
    © 2025 Manish Kumar Yadav | Data Science Portfolio
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(debug=True)
