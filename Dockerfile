# Use an official lightweight Python image as the base
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the dependency file first and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application files (app.py, templates/, static/)
COPY . .

# The Flask app listens on port 5000
EXPOSE 5000

# Start the application
CMD ["python", "app.py"]
