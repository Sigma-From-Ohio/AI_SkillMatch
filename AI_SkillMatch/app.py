from flask import Flask, render_template, request, session
app = Flask(__name__)
app.secret_key = "hackathon_secret_key"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/result', methods=['POST'])
def result():
    q1 = request.form.get('q1')
    q2 = request.form.get('q2')
    q3 = request.form.get('q3')

    if q1 == 'coding' or q2 == 'web':
        skill_path = "Web Development"
        suggestion = ["HTML", "CSS", "JavaScript", "Python Flask"]
        progress = 40
    elif q2 == 'ai':
        skill_path = "Artificial Intelligence"
        suggestion = ["Python", "Data Analysis", "Machine Learning", "AI Tools"]
        progress = 30
    elif q2 == 'soft':
        skill_path = "Soft Skills & Leadership"
        suggestion = ["Public Speaking", "Teamwork", "Time Management", "Decision Making"]
        progress = 50
    else:
        skill_path = "General Learning Path"
        suggestion = ["Digital Literacy", "Critical Thinking", "Basic Programming"]
        progress = 20

 
    session['skill_path'] = skill_path
    session['progress'] = progress

    return render_template('result.html', skill_path=skill_path, suggestion=suggestion)

@app.route('/roadmap')
def roadmap():
    return render_template('roadmap.html')

@app.route('/dashboard')
def dashboard():
    skill_path = session.get('skill_path', "No skill path yet — take the quiz!")
    progress = session.get('progress', 0)
    return render_template('dashboard.html', skill_path=skill_path, progress=progress)

if __name__ == '__main__':
    app.run(debug=True)
