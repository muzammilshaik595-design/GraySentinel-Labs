from flask import Flask, render_template, request

app = Flask(__name__)

RANSOM_NOTE = """
Your files are encrypted by LockBit ransomware.
All files now have .encrypt extension.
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

        # Question 1
        if q1.lower() == "isolate the workstation":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        # Question 2
        if q2.lower() == "lockbit":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        # Question 3
        if q3.lower() == "phishing email":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        # Question 4
        if q4.lower() == "restore from backups":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        # Final Flag
        if (
            q1.lower() == "isolate the workstation" and
            q2.lower() == "lockbit" and
            q3.lower() == "phishing email" and
            q4.lower() == "restore from backups"
        ):
            final_flag = "FLAG{RANSOMWARE_RESPONSE}"

    return render_template(
        'index.html',
        note=RANSOM_NOTE,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
