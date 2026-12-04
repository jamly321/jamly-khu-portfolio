from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactForm


PORTFOLIO_DATA = {
    "owner": {
        "name": "Jamly Khu",
        "initials": "JK",
        "role": "Student · Aspiring Designer & Web Developer",
        "headline": "Driven by Curiosity, Built Through Learning.",
        "hero_statement": (
            "A dedicated student exploring design, web development, and personal growth — "
            "turning every experience into a stepping stone toward a purposeful future."
        ),
        "portrait_path": "portfolio/images/jamly-portrait.jpg",
        "phone": "09317824980",
        "email": "jamlykhu417@gmail.com",
    },
    "introduction": (
        "Hello! Welcome to my personal portfolio! I’m Jamly Khu, a student who enjoys "
        "learning new things and exploring different activities. I believe that every "
        "experience helps me grow, improve my skills, and become a better person. I am "
        "always open to learning, discovering new interests, and working toward my goals."
    ),
    "about": {
        "subtitle": "My Life as a Student",
        "paragraphs": [
            (
                "I am a student who is focused on learning, improving, and reaching my goals. "
                "School helps me gain knowledge, develop my skills, and prepare for my future. "
                "I try to make the most of every opportunity to learn and become more confident "
                "in what I do."
            ),
            (
                "Being a student teaches me responsibility, patience, and time management. "
                "I know that learning takes effort, but I stay motivated to do my best and keep "
                "moving forward even when things are challenging."
            ),
            (
                "My goal is to finish my studies, continue learning, and build a good future "
                "for myself. I believe that hard work, determination, and a positive attitude "
                "can help me achieve my dreams."
            ),
        ],
        "pillars": [
            {
                "number": "01",
                "title": "Responsibility",
                "detail": "Owning my academic commitments and following through with consistency.",
            },
            {
                "number": "02",
                "title": "Patience",
                "detail": "Embracing the learning curve and trusting steady, daily improvement.",
            },
            {
                "number": "03",
                "title": "Time Management",
                "detail": "Balancing coursework, creative tools, and personal recharge thoughtfully.",
            },
            {
                "number": "04",
                "title": "Determination",
                "detail": "Staying motivated through challenges with a positive, forward-looking mindset.",
            },
        ],
    },
    "hobbies_intro": (
        "During my free time, I enjoy doing activities that keep me entertained, active, "
        "and relaxed. These hobbies allow me to have fun, explore my interests, and spend "
        "time doing things I love."
    ),
    "hobbies": [
        {
            "name": "Basketball",
            "category": "Team Sport",
            "image": "portfolio/images/hobbies/basketball.jpg",
            "description": (
                "I enjoy playing basketball because it is fun, keeps me active, and gives me "
                "a chance to improve my teamwork and skills."
            ),
        },
        {
            "name": "Badminton",
            "category": "Racket Sport",
            "image": "portfolio/images/hobbies/badminton.jpg",
            "description": (
                "Playing badminton is one of my favorite activities. It helps me stay active, "
                "enjoy friendly games, and practice focus and coordination."
            ),
        },
        {
            "name": "Hiking",
            "category": "Outdoors",
            "image": "portfolio/images/hobbies/hiking.jpg",
            "description": (
                "I like hiking because I get to explore nature, enjoy fresh air, and experience "
                "peaceful places. It is also a fun way to spend time outdoors."
            ),
        },
        {
            "name": "Watching Movies",
            "category": "Cinema",
            "image": "portfolio/images/hobbies/movies.jpg",
            "description": (
                "I enjoy watching movies during my free time. They entertain me, help me relax, "
                "and let me enjoy different stories and experiences."
            ),
        },
        {
            "name": "Listening to Music",
            "category": "Audio & Focus",
            "image": "portfolio/images/hobbies/music.jpg",
            "description": (
                "Listening to music is another hobby I enjoy. It helps me relax, improve my mood, "
                "and enjoy my free time."
            ),
        },
    ],
    "projects": [
        {
            "index": "01",
            "tag": "Featured Project · Full-Stack Web",
            "title": "Personal Portfolio Website",
            "summary": (
                "A responsive, editorial-style personal portfolio engineered with Python, "
                "Django 5.0.4, SQLite, HTML, CSS, and vanilla JavaScript — showcasing my "
                "student journey, creative toolkit, and hobbies with a validated backend contact system."
            ),
            "highlights": [
                "Responsive desktop, tablet & mobile editorial layout",
                "Django 5.0.4 backend with CSRF-protected SQLite contact form",
                "Refined Sky Blue, Steel Blue & Midnight Blue design system",
            ],
            "stack": ["Django 5.0.4", "Python", "SQLite", "HTML5", "CSS3", "JavaScript"],
        },
        {
            "index": "02",
            "tag": "Design Exploration · UI & Visual Craft",
            "title": "Digital Design & Visual Storytelling",
            "summary": (
                "Building visual fluency through interface layouts in Figma, image refinement "
                "in Adobe Photoshop, and narrative pacing in video editing — focusing on clarity, "
                "balance, and thoughtful presentation."
            ),
            "highlights": [
                "Clean layout grids, typography hierarchy, and component planning",
                "Photo composition, retouching, and visual consistency",
                "Structured editing workflows for engaging student media projects",
            ],
            "stack": ["Figma", "Photoshop", "Video Editing"],
        },
        {
            "index": "03",
            "tag": "Academic Growth · Web Fundamentals",
            "title": "Modern Front-End & Backend Practice",
            "summary": (
                "Strengthening core web engineering foundations by pairing semantic HTML, "
                "modern CSS layout systems, and vanilla JavaScript interactivity with structured "
                "Django models, views, and templates."
            ),
            "highlights": [
                "Clean separation of data models, forms, and template presentation",
                "Accessible navigation, keyboard focus states, and smooth interactions",
                "Iterative problem-solving through hands-on student projects",
            ],
            "stack": ["HTML", "CSS", "JavaScript", "Django"],
        },
    ],
    "toolkit": {
        "design": [
            {
                "name": "Figma",
                "slug": "figma",
                "role": "UI Design & Prototyping",
                "description": "Wireframing, layout grids, and clean interface design.",
            },
            {
                "name": "Photoshop",
                "slug": "photoshop",
                "role": "Image Editing & Retouching",
                "description": "Visual composition, color balancing, and digital graphics.",
            },
            {
                "name": "Video Editing",
                "slug": "video-editing",
                "role": "Motion & Storytelling",
                "description": "Cutting, pacing, audio syncing, and visual storytelling.",
            },
        ],
        "development": [
            {
                "name": "Django",
                "slug": "django",
                "role": "Python Web Framework",
                "description": "Structured backend architecture, forms, ORM, and templates.",
            },
            {
                "name": "JavaScript",
                "slug": "javascript",
                "role": "Interactive Web Behavior",
                "description": "Smooth DOM interactions, async forms, and responsive UI states.",
            },
            {
                "name": "HTML",
                "slug": "html",
                "role": "Semantic Structure",
                "description": "Clean, accessible document architecture for the modern web.",
            },
            {
                "name": "CSS",
                "slug": "css",
                "role": "Visual Design & Layout",
                "description": "Editorial typography, responsive grids, and subtle micro-animations.",
            },
        ],
    },
}


def home(request):
    """Render Jamly Khu's personal portfolio and handle contact form submissions."""
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            success_text = (
                f"Thank you, {contact_message.name}! Your message has been received. "
                "Jamly will get back to you soon."
            )
            if is_ajax:
                return JsonResponse({"success": True, "message": success_text})
            messages.success(request, success_text)
            return redirect(f"{reverse('portfolio:home')}#contact")

        if is_ajax:
            return JsonResponse(
                {
                    "success": False,
                    "message": "Please review the highlighted fields and try again.",
                    "errors": form.errors,
                },
                status=400,
            )
        messages.error(request, "Please review the highlighted fields below and try again.")
    else:
        form = ContactForm()

    context = {
        **PORTFOLIO_DATA,
        "form": form,
    }
    return render(request, "portfolio/index.html", context)
