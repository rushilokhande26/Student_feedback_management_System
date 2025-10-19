# from flask import Flask, request
# from openpyxl import Workbook, load_workbook
# import os
# from datetime import datetime

# app = Flask(__name__)

#         # Use absolute path--------------
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# EXCEL_FILE = os.path.join(BASE_DIR, "feedback_data.xlsx")

#       # Create Excel file if it doesn't exist----------------
# if not os.path.exists(EXCEL_FILE):
#     wb = Workbook()
#     ws = wb.active
#     ws.title = "Feedback"
#     headers = [
#         "Timestamp", "Student Name", "Branch", "Semester", "Teacher Name", "Subject",
#         "Syllabus Covered (%)", "Confidence", "Teaching Satisfaction", "Practicals Count",
#         "Practice Test", "Assignments", "Overall Rating", "Suggestions", "Notes Provided", "Teaching Aids"
#     ]
#     ws.append(headers)
#     wb.save(EXCEL_FILE)

# @app.route("/", methods=["POST"])
# def handle_feedback():
#     try:
#         student_name = request.form.get("student_name")
#         branch = request.form.get("branch")
#         semester = request.form.get("semester")
#         teacher = request.form.get("teacher")
#         subject = request.form.get("subject")
#         syllabus_covered = request.form.get("syllabus_covered")
#         confidence = request.form.get("confidence")
#         teaching_satisfaction = request.form.get("teaching_satisfaction")
#         practicals_count = request.form.get("practicals_count")
#         practice_test = request.form.get("practice_test")
#         assignments = request.form.get("assignments")
#         overall_rating = request.form.get("overall_rating")
#         suggestions = request.form.get("suggestions")
#         notes_provided = request.form.get("notes_provided")
#         teaching_aids_list = request.form.getlist("teaching_aids[]")
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#         teaching_aids_text = ", ".join(teaching_aids_list)

#          # Load and append to Excel------------------
#         wb = load_workbook(EXCEL_FILE)
#         ws = wb.active
#         ws.append([
#             timestamp, student_name, branch, semester, teacher, subject,
#             syllabus_covered, confidence, teaching_satisfaction, practicals_count,
#             practice_test, assignments, overall_rating, suggestions, notes_provided,
#             teaching_aids_text
#         ])
#         wb.save(EXCEL_FILE)

#         return "Thank you! Your feedback has been submitted successfully."
    
#     except Exception as e:
#         return f"Error occurred: {str(e)}"

# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, request
from openpyxl import Workbook, load_workbook
import os
from datetime import datetime
from flask_mail import Mail, Message

app = Flask(__name__)

# Flask-Mail Configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_email@gmail.com'  # Replace with your email
app.config['MAIL_PASSWORD'] = 'your_email_password'   # Replace with your email password
app.config['MAIL_DEFAULT_SENDER'] = 'your_email@gmail.com'

mail = Mail(app)

# Use absolute path--------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE = os.path.join(BASE_DIR, "feedback_data.xlsx")

# Create Excel file if it doesn't exist-----------------
if not os.path.exists(EXCEL_FILE):
    wb = Workbook()
    ws = wb.active
    ws.title = "Feedback"
    headers = [
        "Timestamp", "Student Name", "Branch", "Semester", "Teacher Name", "Subject",
        "Syllabus Covered (%)", "Confidence", "Teaching Satisfaction", "Practicals Count",
        "Practice Test", "Assignments", "Overall Rating", "Suggestions", "Notes Provided", "Teaching Aids"
    ]
    ws.append(headers)
    wb.save(EXCEL_FILE)

@app.route("/", methods=["POST"])
def handle_feedback():
    try:
        # Get form data
        student_name = request.form.get("student_name")
        branch = request.form.get("branch")
        semester = request.form.get("semester")
        teacher = request.form.get("teacher")
        subject = request.form.get("subject")
        syllabus_covered = request.form.get("syllabus_covered")
        confidence = request.form.get("confidence")
        teaching_satisfaction = request.form.get("teaching_satisfaction")
        practicals_count = request.form.get("practicals_count")
        practice_test = request.form.get("practice_test")
        assignments = request.form.get("assignments")
        overall_rating = request.form.get("overall_rating")
        suggestions = request.form.get("suggestions")
        notes_provided = request.form.get("notes_provided")
        teaching_aids_list = request.form.getlist("teaching_aids[]")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        teaching_aids_text = ", ".join(teaching_aids_list)

        # Load and append to Excel------------------
        wb = load_workbook(EXCEL_FILE)
        ws = wb.active
        ws.append([
            timestamp, student_name, branch, semester, teacher, subject,
            syllabus_covered, confidence, teaching_satisfaction, practicals_count,
            practice_test, assignments, overall_rating, suggestions, notes_provided,
            teaching_aids_text
        ])
        wb.save(EXCEL_FILE)

        # Send email notification-------------------
        msg = Message(
            'New Feedback Submitted',
            recipients=['rushilokhande599@gmail.com'],  # Replace with your email address
            body=f"""
            A new feedback has been submitted:

            Timestamp: {timestamp}
            Student Name: {student_name}
            Branch: {branch}
            Semester: {semester}
            Teacher: {teacher}
            Subject: {subject}
            Syllabus Covered: {syllabus_covered}
            Confidence: {confidence}
            Teaching Satisfaction: {teaching_satisfaction}
            Practicals Count: {practicals_count}
            Practice Test: {practice_test}
            Assignments: {assignments}
            Overall Rating: {overall_rating}
            Suggestions: {suggestions}
            Notes Provided: {notes_provided}
            Teaching Aids: {teaching_aids_text}
            """
        )

        mail.send(msg)

        return "Thank you! Your feedback has been submitted successfully."

    except Exception as e:
        return f"Error occurred: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
