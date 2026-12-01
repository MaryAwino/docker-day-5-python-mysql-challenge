# Day 5: Learning Reflection

## Building a Python Application with Flask, MySQL, and Docker Compose

The Day 5 challenge gave me an opportunity to move beyond running individual containers and build a multi-container application with real communication between services.

I built a Flask web application that connects to a separate MySQL database container using Docker Compose.

The application creates a database table, inserts sample data, retrieves the stored records, and displays them in a browser.

This challenge helped me understand how application services, databases, networking, configuration, and persistent storage work together in a containerized environment.

## What I Learned

### 1. Building a custom Python Docker image

I learned how to create a Dockerfile using an official Python base image.

I used `python:3.12-slim` to keep the base image lightweight and installed the required dependencies through `requirements.txt`.

I also learned why dependency files should be copied and installed before the application source code: Docker can reuse the dependency layer when the application code changes.

### 2. Running multiple services with Docker Compose

Previously, I had worked with simpler container setups. This challenge helped me understand how Docker Compose manages multiple services within one project.

I configured two separate services:

- `app` — the Flask application.
- `database` — the MySQL database.

Docker Compose created a shared network and managed the services together.

### 3. Understanding container networking

One important lesson was that containers in the same Docker Compose network can communicate using service names.

Instead of using `localhost` for the database connection, I configured Flask to use:

`DB_HOST=database`

I verified this using `getent hosts database` from inside the application container.

The command successfully resolved `database` to the MySQL container's internal IP address.

This helped me understand Docker's internal DNS and service discovery.

### 4. Managing configuration and credentials

I learned how to pass database configuration through environment variables rather than hardcoding credentials in the application.

I stored the environment file outside the project directory and used Docker Compose's `--env-file` option to load the configuration.

This reinforced the importance of separating application code from sensitive configuration.

### 5. Understanding persistent storage

The most valuable lesson was understanding the difference between container storage and named volumes.

I configured a named volume for MySQL:

`db-data:/var/lib/mysql`

I then tested the setup by removing the containers with `docker compose down` and recreating them.

After recreation, I queried the database and confirmed that the original record was still available.

This demonstrated that the database data was stored independently of the MySQL container.

### 6. Health checks and service readiness

I learned that a container being started does not necessarily mean that the application inside it is ready.

I configured a MySQL health check and used `condition: service_healthy` in `depends_on`.

This helped ensure that the Flask service started after MySQL became healthy.

## Challenges and How I Addressed Them

### Understanding how containers communicate

Initially, container networking required me to understand why the database hostname should be the Compose service name instead of `localhost`.

I reviewed the Compose service configuration and tested name resolution from inside the Flask container.

The successful DNS lookup confirmed that the services could discover each other over the Docker network.

### Managing database credentials

I needed to make database credentials available to both containers without placing them directly in the application code.

I addressed this by creating an environment file outside the project directory and passing it to Docker Compose with `--env-file`.

### Verifying that database data persists

I wanted to confirm that the named volume was actually protecting database data.

I removed the containers without using the `-v` option, recreated the services, and queried the database again.

The original record was still present, confirming that the named volume worked as expected.

## What I Found Most Interesting

The most interesting part was seeing the complete application work across separate containers.

When I opened `http://localhost:5000`, Flask retrieved a record from MySQL and displayed it in the browser.

I also verified the record directly using SQL.

Seeing the same record remain available after container recreation helped me understand the practical value of Docker volumes.

## Key Lessons

Through this challenge, I strengthened my understanding of:

- Docker image creation and custom Dockerfiles.
- Python dependency management.
- Flask application development.
- MySQL database connectivity.
- Docker Compose service orchestration.
- Environment variables and configuration management.
- Docker internal DNS and networking.
- Health checks and service readiness.
- Named volumes and database persistence.
- Troubleshooting and verifying multi-container applications.

## Next Steps

I want to continue improving my containerization skills by exploring:

- Docker health checks and application resilience.
- Secure secrets management.
- Multi-stage Docker builds.
- Docker networking in more complex environments.
- Deploying containerized applications to cloud platforms.
- CI/CD automation for containerized projects.

## Final Reflection

This challenge strengthened my confidence in building and troubleshooting multi-container applications.

I now have a clearer understanding of how a Python application, a database, a Docker network, and persistent storage work together.

It was a valuable step in my continued journey toward becoming a Cloud and DevOps Engineer.