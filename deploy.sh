#!/bin/bash

# Build the Docker image
docker build -t language-mentor .

# Run the Docker container
docker run -p 7860:7860 --name language-mentor-app language-mentor
