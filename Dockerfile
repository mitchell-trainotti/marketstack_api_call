# Use an official Python runtime as a base image
FROM python:3.12

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the working directory
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install -r requirements.txt

# Copy the rest of the application code into the working directory
COPY . .

# Make port 8080 available to the world outside this container (if your script runs a web server)
# EXPOSE 8080 
# (Uncomment this line if your Python script runs a web server and needs to expose a port)

# Define environment variables (optional, for example, if you need to pass API keys)
# ENV API_KEY="your_api_key_here"

# Run your Python script when the container launches
CMD ["python", "main.py"]