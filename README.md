 # Flask Portfolio App
 
 A simple Flask app with Tailwind CSS (via CDN), using Jinja templates and a static assets folder.
 
 ## Quick start
 
 1. Clone repo
 2. Create virtual environment
    - `python3 -m venv .pvenv && source .pvenv/bin/activate`
 3. Install dependencies
    - `pip install -r requirements.txt`
 4. Create `.env` file in the project root with:
    ```
    PORT=5000
    FLASK_ENV=development
    ```
 5. Run
    - `python main.py`
 
 ## Structure
 
 - `main.py` – Flask entry point and routes
 - `templates/` – Jinja templates
   - `base.html` – HTML5 boilerplate, Tailwind via CDN, navbar, content blocks
   - `index.html`, `projects.html`, `skills.html`, `contact.html`
 - `static/` – static assets (CSS/JS/images)
 
 ## Notes
 
 - Tailwind CSS is linked via CDN in `templates/base.html` for simplicity.
