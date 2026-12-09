# College Flask and Docker Demo

A beginner-friendly Flask app with a home page and a `/health` endpoint.

## Prerequisites

Python 3, Git, a GitHub account, and Docker Desktop.

## Run locally

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open <http://localhost:5000> or <http://localhost:5000/health>.

## Git commands used

```powershell
git init -b main
git config user.name "SUBHRA PADHY"
git config user.email "subhrapadhy.dav@gmail.com"
git status
git add .
git commit -m "Create Flask app and Docker setup"
git remote add origin https://github.com/subhrapadhy/college-python-docker-demo.git
git push -u origin main
git switch -c feature/welcome-message
git add app.py
git commit -m "Improve app welcome message"
git push -u origin feature/welcome-message
```

Open a pull request on GitHub, merge it into `main`, and update the local branch with `git pull`. This project used [PR #1](https://github.com/subhrapadhy/college-python-docker-demo/pull/1).

## Build and run with Docker

```powershell
docker build -t college-flask-demo:1.0 .
docker images
docker run -d --name college-flask-app -p 5000:5000 college-flask-demo:1.0
docker ps
docker logs college-flask-app
```

Visit <http://localhost:5000>. To practice stopping and restarting:

```powershell
docker stop college-flask-app
docker start college-flask-app
docker rm -f college-flask-app
```

## Test

Open `/` and confirm the welcome message. Open `/health` and confirm it returns `{"status":"ok"}`.
