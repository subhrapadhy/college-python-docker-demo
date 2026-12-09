# Flask and Docker Assignment

## 1. Create the project
Create a folder and add `app.py`, `requirements.txt`, `Dockerfile`, and `README.md`. The app shows a welcome page and a health check.
```powershell
mkdir college-python-docker-demo
cd college-python-docker-demo
```
**Screenshot:** project files in the folder.

## 2. Start Git and commit
```powershell
git init -b main
git config user.name "SUBHRA PADHY"
git config user.email "subhrapadhy.dav@gmail.com"
git status
git add .
git commit -m "Create Flask app and Docker setup"
```
**Screenshot:** successful commit and clean `git status`.

## 3. Create and connect GitHub repository
Create the public repository `subhrapadhy/college-python-docker-demo`, then run:
```powershell
git remote add origin https://github.com/subhrapadhy/college-python-docker-demo.git
git push -u origin main
```
**Screenshot:** repository page showing the uploaded files.

## 4. Make a change and merge a pull request
```powershell
git switch -c feature/welcome-message
# Edit the welcome message in app.py
git add app.py
git commit -m "Improve app welcome message"
git push -u origin feature/welcome-message
```
On GitHub, open a pull request into `main`, merge it, then run `git switch main` and `git pull`.
**Screenshot:** merged pull request on GitHub.

## 5. Build the Docker image
```powershell
docker build -t college-flask-demo:1.0 .
docker images
```
**Screenshot:** image listed as `college-flask-demo:1.0`.

## 6. Run and test the container
```powershell
docker run -d --name college-flask-app -p 5000:5000 college-flask-demo:1.0
docker ps
```
Open `http://localhost:5000` and `http://localhost:5000/health`.
**Screenshot:** app page open in the browser.

## 7. Check logs and container controls
```powershell
docker logs college-flask-app
docker stop college-flask-app
docker start college-flask-app
docker rm -f college-flask-app
```
**Screenshot:** terminal showing logs and stop/start/remove commands succeeding.

## 8. Document and verify
Write the app purpose, prerequisites, Git commands, Docker commands, and test URLs in `README.md`. Verify both pages in a browser.
**Screenshot:** README opened with the instructions and test URLs visible.
