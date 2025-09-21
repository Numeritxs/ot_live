FROM python:3.11-slim

# Install streamlink
RUN pip install --no-cache-dir streamlink

# Copy your Python file into the container
COPY scripts/main.py /app/main.py

WORKDIR /app

# Run the Python file
CMD ["python", "main.py"]