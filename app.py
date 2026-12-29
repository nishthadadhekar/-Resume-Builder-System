from flask import Flask, render_template, request
from ai_engine.matcher import match_resume

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sem 6'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    resume = request.files['resume']
    job_desc = request.form['job_desc']

    score, keywords = match_resume(resume, job_desc)

    return render_template(
        'result.html',
        score=score,
        keywords=keywords
    )

if __name__ == '__main__':
    app.run(debug=True)
