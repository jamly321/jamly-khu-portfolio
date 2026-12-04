# Jamly Khu — Personal Portfolio

A responsive, editorial-style personal portfolio website built with **Python**, **Django 5.0.4**, **SQLite**, **HTML5**, **CSS3**, and **vanilla JavaScript**.

## Visual Identity
- **Color Palette**: Sky Blue (`#A7D8F0`), Steel Blue (`#5B89B5`), Midnight Blue (`#172B4D`), paired with clean white surfaces and subtle neutral borders.
- **Typography**: `Playfair Display` for expressive editorial headings and `Poppins` for clean body text.
- **Sections**: Navigation (`Home`, `About`, `Work`, `Toolkit`, `Contact`), Hero with portrait, Introduction, About Me (*My Life as a Student*), Hobbies (*Activities I Enjoy*), Project Overview, Toolkit (*Design Tools* & *Development Tools* with recognizable brand logos), and a validated Django Contact section.

## Project Structure
```text
jamly_khu_portfolio/
├── config/                  # Django project settings & root URLs
├── portfolio/               # Portfolio Django application
│   ├── migrations/          # SQLite database migrations
│   ├── static/portfolio/
│   │   ├── css/style.css    # Editorial design system & responsive styles
│   │   ├── js/main.js       # Scroll-spy, reveal animations, AJAX contact form
│   │   └── images/
│   │       ├── jamly-portrait.jpg
│   │       └── hobbies/     # Easy-to-replace hobby visuals
│   ├── templates/portfolio/
│   │   ├── base.html
│   │   └── index.html
│   ├── admin.py             # ContactMessage admin registration
│   ├── forms.py             # Validated Django ContactForm
│   ├── models.py            # ContactMessage SQLite model
│   ├── tests.py             # Automated test suite
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── db.sqlite3
```

## Running Locally

1. **Navigate to the project directory**:
   ```bash
   cd /Users/acemarkalbao/.gemini/antigravity/scratch/jamly_khu_portfolio
   ```

2. **Activate the virtual environment**:
   ```bash
   source venv/bin/activate
   ```
   *(If creating a fresh environment on another machine, use Python 3.10+ and run `pip install -r requirements.txt`.)*

3. **Apply database migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

5. **Open in your browser**:
   Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Viewing Submitted Contact Messages
Messages submitted through the Contact form are saved in `db.sqlite3`. To view them in Django Admin:
```bash
python manage.py createsuperuser
```
Then visit [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

## Replacing Images
- **Portrait**: Replace `portfolio/static/portfolio/images/jamly-portrait.jpg`.
- **Hobby visuals**: Replace any file in `portfolio/static/portfolio/images/hobbies/` (`basketball.svg`, `badminton.svg`, `hiking.svg`, `movies.svg`, `music.svg`) or update the `image` path inside `PORTFOLIO_DATA["hobbies"]` in `portfolio/views.py`.
