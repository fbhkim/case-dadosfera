# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Create a volume for persistent data
VOLUME /app/data

# Define environment variable
ENV PYTHONUNBUFFERED=1

# Run the full pipeline by default
CMD ["sh", "-c", "python src/generate_mock_data.py && python src/ingestion.py && python src/data_quality.py && python src/transformation.py && python src/ml_model.py && python src/dashboard.py && echo 'Pipeline Complete! Dashboard available at /app/dashboard.html'"]
