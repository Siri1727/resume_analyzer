from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader

app = Flask(__name__)

# Folder to save uploaded resumes
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# Extract text from PDF
def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Analyze resume
@app.route("/analyze", methods=["POST"])
def analyze():
    resume = request.files["resume"]
    job_role = request.form["job_role"]

    file_path = os.path.join(app.config["UPLOAD_FOLDER"], resume.filename)
    resume.save(file_path)

    resume_text = extract_text_from_pdf(file_path)

    result = analyze_resume(resume_text, job_role)

    # Pass zipped missing skills to template
    return render_template(
        "result.html",
        result=result,
        zipped_missing=zip(result["missing_skills"], result["missing_tips"])
    )


# Resume analysis logic
def analyze_resume(text, job_role):
    skills_db = {
        "Software Developer": ["python", "java", "c", "c++", "data structures", "oops"],
        "Web Developer": ["html", "css", "javascript", "react", "node"],
        "Data Analyst": ["python", "sql", "pandas", "excel", "matplotlib"],
        "Python Developer": ["python", "flask", "django", "api"],
        "Frontend Developer": ["html", "css", "javascript", "react", "vue"],
        "Backend Developer": ["python", "node", "django", "flask", "sql"],
        "Full Stack Developer": ["html", "css", "javascript", "react", "node", "python", "sql"],
        "Machine Learning Engineer": ["python", "numpy", "pandas", "scikit-learn", "tensorflow", "keras"],
        "Data Scientist": ["python", "r", "sql", "pandas", "numpy", "matplotlib", "seaborn"],
        "DevOps Engineer": ["docker", "kubernetes", "aws", "jenkins", "ci/cd", "linux"],
        "Mobile App Developer": ["java", "kotlin", "flutter", "react native", "swift"],
        "Cloud Engineer": ["aws", "azure", "gcp", "docker", "kubernetes"],
        "Cybersecurity Analyst": ["network security", "firewalls", "python", "linux", "penetration testing"],
        "AI Engineer": ["python", "tensorflow", "keras", "pytorch", "machine learning", "deep learning"],
        "Database Administrator": ["sql", "mysql", "oracle", "postgresql", "backup", "performance tuning"],
        "Network Engineer": ["tcp/ip", "cisco", "routing", "switching", "firewalls"],
        "Software Tester": ["manual testing", "selenium", "java", "python", "test cases", "bug tracking"],
        "UI/UX Designer": ["figma", "adobe xd", "photoshop", "wireframing", "prototyping"],
        "Business Analyst": ["excel", "sql", "requirements gathering", "uml", "powerpoint"],
        "Embedded Systems Engineer": ["c", "c++", "microcontrollers", "arduino", "raspberry pi"],
        "Blockchain Developer": ["solidity", "ethereum", "smart contracts", "web3.js", "python"],
        "Game Developer": ["unity", "c#", "c++", "unreal engine", "3d modeling"],
        "Python Automation Engineer": ["python", "selenium", "pyautogui", "requests", "pandas"]
    }

    skill_tips = {
        "python": "https://www.learnpython.org",
        "java": "https://www.codecademy.com/learn/learn-java",
        "c": "https://www.tutorialspoint.com/cprogramming/",
        "c++": "https://www.learncpp.com/",
        "data structures": "https://www.geeksforgeeks.org/data-structures/",
        "oops": "https://www.tutorialspoint.com/python/python_classes_objects.htm",
        "html": "https://www.w3schools.com/html/",
        "css": "https://www.w3schools.com/css/",
        "javascript": "https://www.javascript.com/learn",
        "react": "https://reactjs.org/tutorial/tutorial.html",
        "vue": "https://vuejs.org/guide/intro.html",
        "node": "https://nodejs.dev/learn",
        "sql": "https://www.w3schools.com/sql/",
        "pandas": "https://pandas.pydata.org/docs/getting_started/index.html",
        "excel": "https://www.excel-easy.com/",
        "matplotlib": "https://matplotlib.org/stable/tutorials/introductory/pyplot.html",
        "numpy": "https://numpy.org/learn/",
        "scikit-learn": "https://scikit-learn.org/stable/tutorial/index.html",
        "tensorflow": "https://www.tensorflow.org/tutorials",
        "keras": "https://keras.io/examples/",
        "docker": "https://www.docker.com/101-tutorial",
        "kubernetes": "https://kubernetes.io/docs/tutorials/",
        "aws": "https://aws.amazon.com/training/",
        "azure": "https://learn.microsoft.com/en-us/training/azure/",
        "gcp": "https://cloud.google.com/training",
        "jenkins": "https://www.jenkins.io/doc/tutorials/",
        "ci/cd": "https://www.redhat.com/en/topics/devops/what-is-ci-cd",
        "linux": "https://www.tutorialspoint.com/unix/index.htm",
        "kotlin": "https://developer.android.com/kotlin",
        "flutter": "https://flutter.dev/docs/get-started",
        "react native": "https://reactnative.dev/docs/getting-started",
        "swift": "https://developer.apple.com/swift/",
        "network security": "https://www.coursera.org/learn/network-security",
        "penetration testing": "https://www.offensive-security.com/pwk-oscp/",
        "r": "https://www.datacamp.com/courses/free-introduction-to-r",
        "manual testing": "https://www.guru99.com/software-testing.html",
        "selenium": "https://www.selenium.dev/documentation/",
        "test cases": "https://www.guru99.com/test-case.html",
        "bug tracking": "https://www.atlassian.com/software/jira",
        "figma": "https://www.figma.com/resources/learn-design/",
        "adobe xd": "https://helpx.adobe.com/xd/tutorials.html",
        "photoshop": "https://helpx.adobe.com/photoshop/tutorials.html",
        "wireframing": "https://www.toptal.com/designers/ui/wireframing-guide",
        "prototyping": "https://www.invisionapp.com/inside-design/prototyping-guide/",
        "requirements gathering": "https://www.tutorialspoint.com/software_engineering/software_requirements.htm",
        "uml": "https://www.uml-diagrams.org/",
        "powerpoint": "https://support.microsoft.com/en-us/office/video-create-your-first-presentation-8c62c2a7-7e18-4dc3-8ed7-1f82a1910d7d",
        "microcontrollers": "https://www.tutorialspoint.com/microcontroller/index.htm",
        "arduino": "https://www.arduino.cc/en/Tutorial/HomePage",
        "raspberry pi": "https://www.raspberrypi.com/learning/",
        "solidity": "https://docs.soliditylang.org/en/v0.8.24/",
        "ethereum": "https://ethereum.org/en/developers/docs/",
        "smart contracts": "https://www.tutorialspoint.com/ethereum/ethereum_smart_contracts.htm",
        "web3.js": "https://web3js.readthedocs.io/en/v1.7.0/",
        "unity": "https://learn.unity.com/",
        "c#": "https://learn.microsoft.com/en-us/dotnet/csharp/",
        "unreal engine": "https://www.unrealengine.com/en-US/onlinelearning-courses",
        "3d modeling": "https://www.blender.org/support/tutorials/",
        "pyautogui": "https://pyautogui.readthedocs.io/en/latest/",
        "requests": "https://docs.python-requests.org/en/latest/"
    }

    # Analyze found and missing skills
    required_skills = skills_db.get(job_role, [])
    found_skills = []
    missing_skills = []
    missing_tips = []

    for skill in required_skills:
        if skill in text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)
            missing_tips.append(skill_tips.get(skill, ""))

    ats_score = int((len(found_skills) / len(required_skills)) * 100) if required_skills else 0

    return {
        "job_role": job_role,
        "ats_score": ats_score,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "missing_tips": missing_tips,
        "found_count": len(found_skills),
        "missing_count": len(missing_skills)
    }


# Run Flask app
if __name__ == "__main__":
    app.run(debug=True)
