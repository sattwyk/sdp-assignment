# syntax=docker/dockerfile:1
FROM python:3.12-slim

# Avoid interactive prompts & reduce image size
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

# Install app deps
WORKDIR /app
COPY docker/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy source
COPY docker/app.py /app/app.py
COPY web /app/web

# Expose the Flask port
EXPOSE 8080

# Start the server
CMD ["python", "/app/app.py"]
