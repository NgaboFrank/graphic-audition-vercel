GRAPHIC AUDITION - VERCEL READY DJANGO PROJECT

Run locally in VS Code:
1. Open this folder in VS Code.
2. Open Terminal.
3. Run:
   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   py manage.py runserver
4. Open: http://127.0.0.1:8000

Deploy to Vercel:
1. Create a GitHub repository.
2. Push this full folder to GitHub:
   git init
   git add .
   git commit -m "Vercel ready Django website"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main

3. Go to Vercel > Add New > Project > Import your GitHub repo.
4. Framework Preset: Other
5. Root Directory: keep default if this folder is the repo root.
6. Deploy.

Important files already added:
- vercel.json
- requirements.txt with Django and whitenoise
- settings.py configured for .vercel.app domains and static files

After deploy, Vercel will give you a link like:
https://your-project.vercel.app
