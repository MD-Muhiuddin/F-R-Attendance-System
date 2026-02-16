# We use a Python image that includes build tools for dlib/AI libraries
FROM python:3.10-slim

# Install system dependencies for OpenCV and dlib
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    libopenblas-dev \
    liblapack-dev \
    libx11-dev \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory to /src to avoid name collision with your 'app' folder
WORKDIR /src

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire backend content into /src
COPY . .

# IMPORTANT: Tell Python that /src is the root for all imports
ENV PYTHONPATH=/src

# Run the FastAPI server
# Since main.py is in the 'app' folder, we use 'app.main:app'
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]