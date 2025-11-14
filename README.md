# Django Project for PythonAnywhere

This is a basic Django project set up for deployment on PythonAnywhere.

## Setup Instructions

1. **On PythonAnywhere:**
   - Create a new PythonAnywhere account at [pythonanywhere.com](https://www.pythonanywhere.com/)
   - Go to the Web tab and create a new web app
   - Choose "Manual Configuration" (not "Django")
   - Select the Python version that matches your local environment

2. **Upload your code:**
   - Option 1: Push to GitHub and clone on PythonAnywhere
   - Option 2: Use the PythonAnywhere files tab to upload your project

3. **Set up virtual environment:**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.8 venv
   workon venv
   pip install -r requirements.txt
   ```

4. **Configure the web app:**
   - In the Web tab, set:
     - Virtualenv: /home/yourusername/.virtualenvs/venv
     - Source code: /home/yourusername/yourproject
     - Working directory: /home/yourusername/yourproject
     - WSGI configuration file: Edit it to point to your project's wsgi.py

5. **Set up static files:**
   - In the Web tab, add a static files entry:
     - URL: /static/
     - Directory: /home/yourusername/yourproject/staticfiles

6. **Run migrations and create superuser:**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. **Reload your web app**

## Local Development

1. Create and activate virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Create superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

5. Run development server:
   ```bash
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/ in your browser
