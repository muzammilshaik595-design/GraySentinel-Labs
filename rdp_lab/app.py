from flask import Flask, render_template, request

app = Flask(__name__)

RDP_LOG = """
Event ID: 4624
Logon Type: 10
Source Workstation: WS-032
Target Server: DC-01
User: Administrator
Time: 03:00 AM

Task Created: backup_update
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

        if q1.lower() == "10":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2.lower() == "ws-032":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "3 am":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "scheduled task creation":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "disable admin account":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "10" and
            q2.lower() == "ws-032" and
            q3.lower() == "3 am" and
            q4.lower() == "scheduled task creation" and
            q5.lower() == "disable admin account"
        ):
            final_flag = "FLAG{LATERAL_MOVEMENT_RDP}"

    return render_template(
        'index.html',
        log=RDP_LOG,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
