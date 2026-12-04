from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/resume")
def resume():
    return render_template("resume.html")

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    education = request.form["education"]
    skills = request.form["skills"]
    projects = request.form.get("projects", "")
    experience = request.form.get("experience", "")
    certifications = request.form.get("certifications", "")
    father_name = request.form.get("father_name", "")
    mother_name = request.form.get("mother_name", "")
    dob = request.form.get("dob", "")
    address = request.form.get("address", "")
    date = request.form.get("date", "")
    place = request.form.get("place", "")

    return render_template(
        "result.html",
        name=name,
        email=email,
        phone=phone,
        education=education,
        skills=skills,
        projects=projects,
        experience=experience,
        certifications=certifications,
        father_name=father_name,
        mother_name=mother_name,
        dob=dob,
        address=address,
        date=date,
        place=place
    )

if __name__ == "__main__":
    app.run(debug=True)