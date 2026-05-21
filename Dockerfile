# Use the official Python image from the Docker Hub
FROM python:3.9-slim

# Set environment variables to allow oTree to bind to all IPs
ENV HOST=0.0.0.0
ENV LISTEN_PORT=8081
ENV DATABASE_URL=postgres://carlo_otree:0treeI%24FuN@user-db.user-db.svc.cluster.local/carlo_otree
ENV OTREE_AUTH_LEVEL=STUDY
ENV OTREE_ADMIN_PASSWORD=0treeIsFuN
#ENV DA_URL=https://datif-pz-dist-sbx-app-01.azurewebsites.net/
#ENV PP_URL=https://www.kit.edu/privacypolicy.php/
#ENV END_URL=https://www.prolific.com/

# Install necessary dependencies (like git for version control)
RUN apt-get update && apt-get install -y git

# Copy the requirements.txt file into the container at /app/
COPY ./requirements.txt /app/requirements.txt

# Install the dependencies listed in requirements.txt
RUN pip install --no-cache-dir --upgrade -r /app/requirements.txt

# Set the working directory to /app
WORKDIR /app

# Copy the entire project to the container at /app/
COPY . .

# Set the default command to run oTree dev server
EXPOSE 8081
CMD ["otree", "prodserver", "8081"]
