# Use Python 3.12
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Prevent Python buffering
ENV PYTHONUNBUFFERED=1

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Start application
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]