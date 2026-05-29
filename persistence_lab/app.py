from flask import Flask, render_template, request

app = Flask(__name__)

TASK_INFO = """
Scheduled Task Name: UpdateTask

Trigger: Every Hour

Action:
C:\\Windows\\Temp\\updater.exe

Event ID: 4698

Network Activity:
Connects to malicious C2 server
"""

@app.route('/', methods=['GET', 'POST'])
def home():

    results = []
    final_flag = ""

    if request.method == 'POST':

        q1 = request.form.get('q1')
        q2 = request.form.get('q2')
        q3 = request.form.get('q3')
        q4 = request.form.get('q4')
        q5 = request.form.get('q5')

        if q1.lower() == "event 4698":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2.lower() == "every hour":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "yes":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "delete task and quarantine file":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "similar tasks":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "event 4698" and
            q2.lower() == "every hour" and
            q3.lower() == "yes" and
            q4.lower() == "delete task and quarantine file" and
            q5.lower() == "similar tasks"
        ):
            final_flag = "FLAG{SCHEDULED_TASK_PERSIST}"

    return render_template(
        'index.html',
        task=TASK_INFO,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
