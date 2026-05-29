from flask import Flask, render_template, request

app = Flask(__name__)

FIREWALL_ALERT = """
Firewall Change Alert

Rule Name:
Allow RDP External

Protocol:
TCP 3389

Source:
ANY

Destination:
Sensitive-App-Server

Changed By:
svc_firewall

Change Request:
NOT FOUND

Connections Observed:
203.0.113.55
198.51.100.23

Status:
Suspicious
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

        if q1.lower() == "svc_firewall":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2.lower() == "yes":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "yes":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "remove rule and isolate server":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "rotate credentials":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "svc_firewall" and
            q2.lower() == "yes" and
            q3.lower() == "yes" and
            q4.lower() == "remove rule and isolate server" and
            q5.lower() == "rotate credentials"
        ):
            final_flag = "FLAG{UNAUTHORIZED_FW_RULE}"

    return render_template(
        'index.html',
        alert=FIREWALL_ALERT,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
