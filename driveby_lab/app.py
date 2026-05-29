from flask import Flask, render_template, request

app = Flask(__name__)

INCIDENT = """
Browser Exploitation Alert

Parent Process:
chrome.exe

Child Process:
powershell.exe

Network Connection:
185.220.101.34

Downloaded File:
payload.exe

SHA256:
A1B2C3D4E5F67890ABCDEF1234567890

Persistence:
Scheduled Task Created

Domain:
malicious-site.com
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

        if q1.lower() == "chrome.exe -> powershell.exe":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2 == "185.220.101.34":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "a1b2c3d4e5f67890abcdef1234567890":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "scheduled task":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "malicious-site.com":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "chrome.exe -> powershell.exe" and
            q2 == "185.220.101.34" and
            q3.lower() == "a1b2c3d4e5f67890abcdef1234567890" and
            q4.lower() == "scheduled task" and
            q5.lower() == "malicious-site.com"
        ):
            final_flag = "FLAG{DRIVE_BY_DOWNLOAD}"

    return render_template(
        'index.html',
        incident=INCIDENT,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
