from flask import Flask, render_template, request

app = Flask(__name__)

EMAIL = """
From: support@paypal.com
To: employee@company.com
Subject: Verify Your Account

Dear User,

Your PayPal account has been limited.
Please verify immediately:

https://verify-account.pages.dev

Attachment: invoice.xlsm

SPF: FAIL
DKIM: FAIL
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

        # Q1
        if q1.lower() == "fail":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        # Q2
        if q2.lower() == "pages.dev":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        # Q3
        if q3.lower() == "yes":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        # Q4
        if q4.lower() == "report and block":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if (
            q1.lower() == "fail" and
            q2.lower() == "pages.dev" and
            q3.lower() == "yes" and
            q4.lower() == "report and block"
        ):

            final_flag = "FLAG{PHISHING_EMAIL}"

    return render_template(
        'index.html',
        email=EMAIL,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
