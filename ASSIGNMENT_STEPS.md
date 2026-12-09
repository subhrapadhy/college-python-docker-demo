# Flask and Docker Assignment

1. **Create the app:** Add `app.py`, `requirements.txt`, `Dockerfile`, `.dockerignore`, and `README.md` in the project folder. Use `Get-ChildItem` to show the files. **Screenshot:** file list.

2. **Initialize Git and commit:**
   ```powershell
   git init -b main
   git config user.name "SUBHRA PADHY"
   git config user.email "subhrapadhy.dav@gmail.com"
   git status
   git add .
   git commit -m "Create Flask app and Docker setup"
   ```
   **Screenshot:** commit result and clean `git status`.

3. **Create GitHub repository:** Create public repo `subhrapadhy/college-python-docker-demo`, then run `git remote add origin https://github.com/subhrapadhy/college-python-docker-demo.git` and `git push -u origin main`. **Screenshot:** repo page with uploaded files.

4. **Create and merge a feature PR:** Run `git switch -c feature/welcome-message`, edit `app.py`, then `git add app.py`, `git commit -m "Improve app welcome message"`, and `git push -u origin feature/welcome-message`. Open and merge [PR #1](https://github.com/subhrapadhy/college-python-docker-demo/pull/1); finish with `git switch main` and `git pull`. **Screenshot:** merged PR.

5. **Build the image:** Run `docker build -t college-flask-demo:1.0 .` and `docker images`. **Screenshot:** image listing.

6. **Run and test:** Run `docker run -d --name college-flask-app -p 5000:5000 college-flask-demo:1.0` and `docker ps`; open `http://localhost:5000` and `/health`. **Screenshot:** app in browser.

7. **Check container controls:** Run `docker logs college-flask-app`, `docker stop college-flask-app`, `docker start college-flask-app`, and `docker rm -f college-flask-app`. **Screenshot:** successful log and lifecycle commands.

8. **Document and verify:** README explains the app, prerequisites, Git, Docker, and test URLs. Check both app pages. **Screenshot:** README and test URLs.
