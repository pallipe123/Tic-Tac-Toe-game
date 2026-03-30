FROM python:3.10-slim

WORKDIR /app

# Copy project files
COPY requirements_server.txt .
RUN pip install --no-cache-dir -r requirements_server.txt

COPY . .

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/api/health')" || exit 1

# Run API
CMD ["python", "api_server.py"]
