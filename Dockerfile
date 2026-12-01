# Start with an official lightweight Python image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the dependency list into the container
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy our application code into the container
COPY app.py .

# Document the port used by Flask
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
