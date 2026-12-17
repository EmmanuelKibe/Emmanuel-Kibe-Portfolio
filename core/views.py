from django.shortcuts import render

# Fill in the empty values. Empty ones show as labelled placeholders on the site.
RESUME_URL = "/static/core/Emmanuel-Kibe-Resume.pdf"
ATTACHMENT = ("As an ICT intern at the Office of the Registrar of Political Parties (May to September 2026), "
              "I tested three in-house systems, reported issues to the development team and supported staff computers and printers.")
GITHUB = "https://github.com/EmmanuelKibe"

PROJECTS = [
    {"name": "MedTrack", "image": "core/images/medtrack.webp",
     "text": "Add each medicine with its dosage and frequency, then view, edit or delete it. Daily email reminders can be switched on per medicine.",
     "tech": "Django, Tailwind CSS, SQLite", "code": GITHUB + "/medicine-dose-tracker", "demo": "https://medtrack-app-ca93.onrender.com/"},
    {"name": "Green Path Ecologistics API", "image": "",
     "text": "An API that helps quantify the environmental impact of supply chains by calculating carbon emissions from shipping data.",
     "tech": "Django REST Framework, PostgreSQL, Celery, Redis, Docker", "code": GITHUB + "/Green-Path-Eco-Logistics-API", "demo": "https://green-path-eco-logistics-api-1.onrender.com/"},
    {"name": "Task Manager", "image": "core/images/tasks.webp",
     "text": "A simple application for organising and managing tasks efficiently.",
     "tech": "Django, Docker", "code": GITHUB + "/Task-Manager", "demo": "https://task-manager-xi-one-35.vercel.app/"},
]

SKILLS = [
    ("Backend", "Python, Django, Django REST Framework, REST APIs, Celery, Redis"),
    ("Frontend", "JavaScript, HTML, CSS, Tailwind CSS"),
    ("Databases", "PostgreSQL, SQL"),
    ("Tools", "Git, GitHub, Docker, Linux, Postman"),
    ("Training", "ALX Back-End Professional Development (2025 to 2026)"),
]


def index(request):
    return render(request, "core/index.html", {
        "projects": PROJECTS, "skills": SKILLS, "resume_url": RESUME_URL,
        "attachment": ATTACHMENT, "github": GITHUB,
        "email": "emmanuelkibe148@gmail.com",
        "linkedin": "https://linkedin.com/in/emmanuelkibe",
    })
