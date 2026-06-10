from flask import Flask, request, render_template
from evaluator import process_evaluation

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/evaluate', methods=['POST'])
def evaluate():
    job_description = request.form.get('job_description', '')
    cv = request.form.get('cv', '')

    mock_data = process_evaluation(job_description, cv)

    return render_template('result.html', **mock_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
