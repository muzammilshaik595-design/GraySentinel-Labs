from flask import Flask, render_template, request

app = Flask(__name__)

USB_LOG = """
USB Device Inserted

Device:
Kingston USB

Time:
02:00 PM

User:
jdoe

File Executed:
D:\\payload.exe

Events:
2003
4663

Network Activity:
Beaconing to malicious server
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

        if q1.lower() == "2003 and 4663":
            results.append("Q1 Correct")
        else:
            results.append("Q1 Incorrect")

        if q2.lower() == "jdoe":
            results.append("Q2 Correct")
        else:
            results.append("Q2 Incorrect")

        if q3.lower() == "yes":
            results.append("Q3 Correct")
        else:
            results.append("Q3 Incorrect")

        if q4.lower() == "isolate host":
            results.append("Q4 Correct")
        else:
            results.append("Q4 Incorrect")

        if q5.lower() == "user awareness training":
            results.append("Q5 Correct")
        else:
            results.append("Q5 Incorrect")

        if (
            q1.lower() == "2003 and 4663" and
            q2.lower() == "jdoe" and
            q3.lower() == "yes" and
            q4.lower() == "isolate host" and
            q5.lower() == "user awareness training"
        ):
            final_flag = "FLAG{USB_DROPPER}"

    return render_template(
        'index.html',
        usb_log=USB_LOG,
        results=results,
        final_flag=final_flag
    )

if __name__ == '__main__':
    app.run(debug=True)
