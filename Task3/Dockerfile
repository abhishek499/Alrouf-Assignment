# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
# We use --no-cache-dir to keep the image small
RUN pip install --no-cache-dir -r requirements.txt

# Run ingestion during build (optional, but good for "ready to run" image)
# Or we can run it at startup. Let's run it at build time to bake the index in.
RUN python src/ingest.py

# Make port 80 available to the world outside this container (if we had a web app)
# For CLI, we don't need EXPOSE but good practice if we expand
# EXPOSE 80

# Run cli.py when the container launches
CMD ["python", "src/cli.py"]
