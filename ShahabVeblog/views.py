from django.shortcuts import render
from projects_app.models import Project, Skill, Certificate, Teaches

# Customize your team landing page content here.
TEAM = {
    "name": "Flow Team",
    "tagline": "Creative Developers",
    "headline": "Transforming Ideas Into Beautiful Experiences",
    "description": (
        "We craft digital experiences that captivate, engage, and inspire "
        "through thoughtful design and innovative solutions."
    ),
    "mission_title": "Our Mission",
    "mission": (
        "We are a small, focused team of builders who turn ambitious ideas "
        "into polished products. From web apps to automation, we combine "
        "clean code, sharp design, and clear communication to ship work that "
        "lasts."
    ),
    "members": [
        {
            "name": "Shahab Hamidi",
            "role": "Lead Developer",
            "bio": "Full-stack developer passionate about Django, clean architecture, and user-centered design.",
            "initials": "SH",
        },
        {
            "name": "Alex Rivera",
            "role": "UI/UX Designer",
            "bio": "Creates intuitive interfaces and design systems that feel effortless to use.",
            "initials": "AR",
        },
        {
            "name": "Jordan Lee",
            "role": "Backend Engineer",
            "bio": "Builds reliable APIs, databases, and infrastructure that scale with your product.",
            "initials": "JL",
        },
        {
            "name": "Sam Chen",
            "role": "DevOps & QA",
            "bio": "Keeps deployments smooth, pipelines fast, and quality high across every release.",
            "initials": "SC",
        },
    ],
    "services": [
        {
            "title": "Web Development",
            "description": "Modern, responsive websites and web apps built with Django, React, and proven stacks.",
            "icon": "🌐",
        },
        {
            "title": "Product Design",
            "description": "Wireframes, prototypes, and polished UI that align with your brand and users.",
            "icon": "🎨",
        },
        {
            "title": "API & Integrations",
            "description": "RESTful APIs, third-party integrations, and automation that connect your tools.",
            "icon": "⚡",
        },
        {
            "title": "Consulting & Support",
            "description": "Code reviews, architecture guidance, and ongoing maintenance when you need a partner.",
            "icon": "🤝",
        },
    ],
    "social": {
        "instagram": "https://instagram.com/shahab__26",
        "linkedin": "https://linkedin.com/in/shahab-hamidi-008a27372/",
        "github": "https://github.com/ShahabHamidii",
    },
    "contact_cta": (
        "Ready to bring your vision to life? Tell us about your project — "
        "we're always excited to collaborate on something new."
    ),
    "footer_text": "Flow Team. All rights reserved.",
}


def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    certificates = Certificate.objects.all()
    teaches = Teaches.objects.all()
    return render(
        request,
        "index.html",
        {
            "team": TEAM,
            "projects": projects,
            "skills": skills,
            "certificates": certificates,
            "teaches": teaches,
        },
    )
