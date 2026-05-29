from flask import Flask, render_template, request

app = Flask(__name__)

ATTACK_LOG = """
DDoS Incident Report

Server:
web01.company.com

Port:
80

Traffic:
5,000,000 packets/minute

Pattern:
SYN Flood

Source:
Thousands of IP addresses

Status:
Website unavailable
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

        if q1.lower() == "ddos":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2.lower() == "enable ddos protection":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "syn flood":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "rate limiting":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "improve ddos mitigation":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "ddos" and
            q2.lower() == "enable ddos protection" and
            q3.lower() == "syn flood" and
            q4.lower() == "rate limiting" and
            q5.lower() == "improve ddos mitigation"
        ):
            final_flag = "FLAG{DDOS_MITIGATION}"

    return render_template(
        'index.html',
        attack=ATTACK_LOG,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
