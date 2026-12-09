# Student Task Manager

A simple Flask web application to manage student tasks, built for a college assignment on **Python, Git, GitHub and Docker**.

- **Student:** SUBHRA PADHY (Regd. No. 25E116A19)
- **Department:** Computer Science and Engineering, Faculty of Engineering and Technology, ITER
- **Subject:** ITD (GET 1433)
- **Repository:** https://github.com/subhrapadhy/college-python-docker-demo

## Features

1. Add a task
2. Display all tasks
3. Delete a task
4. Give each task a priority: High, Medium or Low
5. `/health` page that returns `{"status": "ok"}`

Tasks are stored in a Python list in memory, so they are cleared when the app restarts.

## Technologies Used

- Python 3 and Flask
- HTML and CSS
- Git and GitHub
- Docker

## Project Structure

```
college-python-docker-demo/
├── app.py               # Flask app: routes to add, view and delete tasks
├── requirements.txt     # Python packages needed (Flask)
├── Dockerfile           # Steps to build the Docker image
├── .dockerignore        # Files Docker should not copy
├── .gitignore           # Files Git should not track
├── README.md            # This file
├── ASSIGNMENT_STEPS.md  # Notes from the earlier welcome-page version
├── templates/
│   └── index.html       # Web page
└── static/
    └── style.css        # Page styling
```

## Prerequisites

- Python 3.10 or newer, with pip
- Git
- Docker Desktop
- A GitHub account

## Installation (without Docker)

```bash
git clone https://github.com/subhrapadhy/college-python-docker-demo.git
cd college-python-docker-demo
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000 in your browser.

## Git Commands Used

```bash
git config user.name "SUBHRA PADHY"        # set your name
git config user.email "subhrapadhy.dav@gmail.com"
git status                                 # see changed files
git add app.py .gitignore                  # stage files
git commit -m "Convert app into Student Task Manager (add, view, delete)"
git add templates static
git commit -m "Add task manager HTML template and CSS"
git log --oneline                          # see commit history
git push -u origin main                    # upload to GitHub
```

## GitHub Workflow

1. Create a feature branch: `git checkout -b feature/task-priority`
2. Make the change and test it.
3. Commit it: `git add app.py templates/index.html` and `git commit -m "Add task priority (High/Medium/Low)"`
4. Push the branch: `git push -u origin feature/task-priority`
5. Open a Pull Request on GitHub from `feature/task-priority` into `main` ([PR #2](https://github.com/subhrapadhy/college-python-docker-demo/pull/2)).
6. Review it and click **Merge pull request**.
7. Update your local copy: `git checkout main` and `git pull origin main`

## Dockerfile Explanation

| Line | What it does |
|------|--------------|
| `FROM python:3.12-slim` | Starts from a small official Python image |
| `WORKDIR /app` | Uses `/app` as the folder inside the container |
| `COPY requirements.txt .` | Copies the dependency list |
| `RUN pip install --no-cache-dir -r requirements.txt` | Installs Flask |
| `COPY . .` | Copies the app, templates and static files |
| `EXPOSE 5000` | Says the app uses port 5000 |
| `CMD ["python", "app.py"]` | Starts the app when the container runs |

## Docker Build

```bash
docker build -t college-python-docker-demo:v1 .
docker images
```

## Docker Run

```bash
docker run -d -p 5000:5000 --name college-python-docker-container college-python-docker-demo:v1
docker ps
```

`-d` runs the container in the background, `-p 5000:5000` connects port 5000 on your computer to port 5000 in the container, and `--name` gives the container a name.

## Testing the Application

1. Open http://localhost:5000.
2. Type a task, pick a priority and click **Add Task**. The task appears in the list with a coloured badge.
3. Click **Delete** next to a task. The task is removed.
4. Open http://localhost:5000/health. It should show `{"status":"ok"}`.

## Docker Management Commands

```bash
docker ps                                          # list running containers
docker logs college-python-docker-container        # show the app's logs
docker stop college-python-docker-container        # stop the container
docker start college-python-docker-container       # start it again
docker rm -f college-python-docker-container       # remove the container
docker ps -a                                       # confirm it is gone
docker images                                      # the image is still there
```

The image `college-python-docker-demo:v1` is kept, so you can run a new container from it at any time.
