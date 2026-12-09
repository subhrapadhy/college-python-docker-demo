from flask import Flask, jsonify, render_template, request, redirect, url_for

app = Flask(__name__)

# Tasks are kept in a simple Python list (no database needed)
tasks = []


@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    priority = request.form.get("priority", "Medium")
    if priority not in ["High", "Medium", "Low"]:
        priority = "Medium"
    if title:
        tasks.append({"title": title, "priority": priority})
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for("index"))


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    # host 0.0.0.0 lets Docker forward requests into the container
    app.run(host="0.0.0.0", port=5000)
