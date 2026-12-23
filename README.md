<h1 align="center" style="font-weight: bold;">Noto</h1>

<p align="center">
 <a href="#about">About</a> •
 <a href="#layout">Layout</a> •
 <a href="#features">Features</a> •
 <a href="#tech">Tech Stack</a> •
 <a href="#started">Getting Started</a> •
 <a href="#contribute">Contributing</a>
</p>

<p align="center">
  <b>Organize and share your thoughts, projects, ideas and reminders effortlessly</b>
</p>

<div align="center">
  <img src="/static/img/banner.png" alt="Noto Banner" width="800" />
</div>

<h2 id="about">📋 About</h2>

Noto is a Django web app for keeping personal notes and shared project material in one place. You can give someone read or edit access to a single note or share an entire folder when you work together on a project.

Noto was created as a personal project to learn Python, Django and Django REST Framework.

<h2 id="layout">🎨 Layout</h2>

<div align="center">
  <img src="/static/img/home.png" alt="Noto home page" width="800" />
</div>

<h2 id="features">🛠️ Features</h2>

- User authentication
- Create, list, detail, edit and delete notes, folders, permissions and tags
- Favorite and restore notes
- Share notes and folders with other users
- API endpoints for every system operation

<h2 id="tech">💻 Tech Stack</h2>

- Python
- Tailwind CSS
- Django and Django REST Framework
- PostgreSQL
- Docker, Docker Compose and NGINX

<h2 id="started">🚀 Getting Started</h2>

<h3>Prerequisites</h3>

- Git
- Docker & Docker Compose

<h3>Cloning</h3>

```bash
git clone https://github.com/lucasNBS/noto.git
cd noto
```

<h3>Config .env variables</h3>

Rename `.env.example` file to `.env` or create your own `.env`using `.env.example` as reference

<h3>Starting</h3>

```bash
docker compose up --build
```

Project will be running on http://localhost:8000

API Docs will be running on http://localhost:8000/api/docs/

<h2 id="contribute">📫 Contributing</h2>

Found a bug or something that doesn't seem correct? Have ideas for new features? Think that some section of the code can be improved?

Feel free to [create a new issue](https://github.com/lucasNBS/noto/issues/new)
