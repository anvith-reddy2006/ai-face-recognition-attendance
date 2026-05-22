from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
import face_recognition
from datetime import datetime
import os

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'

db = SQLAlchemy(app)

class Attendance(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    time = db.Column(db.String(100))

known_image = face_recognition.load_image_file(
    "known_faces/anvith.jpg"
)

known_encoding = face_recognition.face_encodings(
    known_image
)[0]

@app.route('/', methods=['GET', 'POST'])
def index():

    result = None

    if request.method == 'POST':

        file = request.files['image']

        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            file.filename
        )

        file.save(filepath)

        unknown_image = face_recognition.load_image_file(
            filepath
        )

        unknown_encodings = face_recognition.face_encodings(
            unknown_image
        )

        if len(unknown_encodings) > 0:

            match = face_recognition.compare_faces(
                [known_encoding],
                unknown_encodings[0]
            )

            if match[0]:

                result = "Anvith"

                attendance = Attendance(
                    name=result,
                    time=datetime.now().strftime("%H:%M:%S")
                )

                db.session.add(attendance)
                db.session.commit()

            else:
                result = "Unknown"

    attendance = Attendance.query.all()

    return render_template(
        'index.html',
        result=result,
        attendance=attendance
    )

if __name__ == '__main__':

    os.makedirs('uploads', exist_ok=True)

    with app.app_context():
        db.create_all()

    app.run(debug=True)
