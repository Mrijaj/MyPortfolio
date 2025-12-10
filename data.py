OWNER_NAME = "Ijaj Hussain"

NAV_MENU = [
    {"label": "Home", "url": "/", "is_cta": False},
    {"label": "About Me", "url": "/about", "is_cta": False},
    {"label": "Resume", "url": "/resume", "is_cta": False},
    {"label": "Blog", "url": "/blog", "is_cta": False},
    {"label": "Contact Me", "url": "/contact", "is_cta": True},
]

SOCIAL_LINKS = [
    {"icon": "fab fa-github", "url": "#"},
    {"icon": "fab fa-linkedin", "url": "#"},
    {"icon": "fab fa-twitter", "url": "#"},
]

BLOG_POSTS = [
    {
        "id": 1,
        "title": "Starting My Developer Journey",
        "date": "2023-10-15",
        "summary": "Here is how I started learning Python...",
        "content": "Full detailed article...",
    },
    {
        "id": 2,
        "title": "Why I Love Flask",
        "date": "2024-01-20",
        "summary": "Flask is lightweight and flexible...",
        "content": "Full content...",
    }
]

RESUME_DATA = {
    "experience": [
        {
            "role": "Backend Developer Intern",
            "company": "Tech Solutions Ltd",
            "period": "2023 - Present",
            "description": "Developing REST APIs using Python.",
        }
    ],
    "education": [
        {
            "degree": "Bachelor of Computer Science",
            "school": "G.H Raisoni College Of Engineering & Management",
            "period": "2019 - 2023",
        }
    ],
    "skills": ["Python", "Flask", "Tailwind", "SQL", "AWS"],
}

# ⭐ ADD THIS LAST
# Path inside /app/static/
RESUME_PDF = "files/Mr_ijaj_hussain_6202736628_Resume.pdf"
