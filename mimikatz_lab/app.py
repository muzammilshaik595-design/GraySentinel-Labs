from flask import Flask, render_template, request

app = Flask(__name__)

ALERT = """
EDR ALERT

Process: mimikatz.exe
Target Process: lsass.exe

Command:
sekurlsa::logonpasswords

Parent Process:
powershell.exe

Severity: Critical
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

        if q1.lower() == "mimikatz":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2.lower() == "sekurlsa::logonpasswords":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "powershell.exe":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "isolate host and reset passwords":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "other systems":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "mimikatz" and
            q2.lower() == "sekurlsa::logonpasswords" and
            q3.lower() == "powershell.exe" and
            q4.lower() == "isolate host and reset passwords" and
            q5.lower() == "other systems"
        ):
            final_flag = "FLAG{CREDENTIAL_DUMPING}"

    return render_template(
        'index.html',
        alert=ALERT,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
