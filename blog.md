# Building a Flask and MySQL Application with Docker Compose

*A practical walkthrough from the KUZA DEV 7 Days of Docker Challenge – AWS re/Start Cohort 15*

## Introduction

For Day 5 of the Docker challenge, I moved from running individual containers to building a multi-container Python application.

The goal was to create a Flask web application that communicates with a MySQL database running in a separate container.

I used Docker Compose to manage both services, configure their environment variables, establish networking, and persist database data using a named volume.

This walkthrough documents the implementation and the lessons I learned along the way.

## 1. Preparing the Project

I created a project directory named `Day5` and organized the application files inside it.

The project included:

- `app.py` — Flask application.
- `requirements.txt` — Python dependencies.
- `Dockerfile` — instructions for building the custom Python image.
- `docker-compose.yml` — configuration for the Flask and MySQL services.
- `.gitignore` — files and directories excluded from Git.
- `screenshots/` — implementation evidence.

I also created a separate environment file outside the project directory to store database credentials.

This kept sensitive configuration separate from the application source code.

## 2. Creating the Python Dependencies

I created `requirements.txt` with:

```text
Flask
mysql-connector-python
```

Flask provides the web framework, while MySQL Connector allows Python to communicate with MySQL.

Keeping dependencies in a separate file makes it easier to install and reproduce the application's environment.

## 3. Building the Flask Application

I created `app.py` and imported the required modules:

```python
import os
from flask import Flask
import mysql.connector
from mysql.connector import Error
```

I initialized the Flask application:

```python
app = Flask(__name__)
```

Next, I configured the database connection using environment variables:

```python
DB_HOST = os.environ.get("DB_HOST", "database")
DB_USER = os.environ.get("DB_USER", "mary")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("DB_NAME", "day5_db")
```

This allowed the application to receive database settings from Docker Compose rather than hardcoding credentials.

### Connecting to MySQL

I created a function called `get_database_data()`.

It establishes a connection to MySQL using the configured host, username, password, and database name.

Once connected, the function:

1. Creates the `challenge_data` table if it does not exist.
2. Inserts a sample record.
3. Updates the sample record if its primary key already exists.
4. Retrieves records using a SELECT statement.
5. Returns the retrieved rows.
6. Closes the database cursor and connection.

The sample message is:

`Flask successfully connected to MySQL!`

### Displaying the data in a browser

I created a Flask route:

```python
@app.route("/")
def home():
```

When a user visits the home page, Flask calls the database function and builds an HTML table using the retrieved records.

I configured the application to listen on:

```python
app.run(host="0.0.0.0", port=5000)
```

Using `0.0.0.0` allows the Flask server to accept connections through the container's network interfaces.

## 4. Creating the Dockerfile

I used the official Python 3.12 Slim image as the base image.

My Dockerfile:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
```

### Why these instructions?

- `FROM` selects the Python base image.
- `WORKDIR` creates and selects the application working directory.
- `COPY` transfers the dependency file and application code into the image.
- `RUN` installs the required Python packages.
- `EXPOSE` documents the port used by Flask.
- `CMD` starts the Flask application when the container runs.

I copied and installed dependencies before copying `app.py` to make better use of Docker's build cache.

## 5. Configuring Docker Compose

I created `docker-compose.yml` to define the two services.

The Flask service uses:

```yaml
app:
  build: .
  container_name: day5-python-app
  ports:
    - "5000:5000"
  environment:
    DB_HOST: database
    DB_USER: ${DB_USER}
    DB_PASSWORD: ${DB_PASSWORD}
    DB_NAME: ${DB_NAME}
  depends_on:
    database:
      condition: service_healthy
```

The `build: .` instruction tells Docker Compose to build the custom image using the Dockerfile in the current directory.

The port mapping publishes container port 5000 on host port 5000.

The database service uses the official MySQL image:

```yaml
database:
  image: mysql:8
```

I supplied the database configuration through environment variables.

### Database health check

I configured a health check using `mysqladmin ping`.

This checks whether MySQL is responding before Docker Compose starts the Flask application.

Using `condition: service_healthy` helps avoid starting the application before the database is ready.

### Named volume

I configured persistent storage:

```yaml
volumes:
  - db-data:/var/lib/mysql
```

At the bottom of the Compose file, I declared:

```yaml
volumes:
  db-data:
```

This creates a Docker-managed named volume for the MySQL data directory.

## 6. Validating the Docker Compose Configuration

Before building the containers, I checked the Compose configuration:

```bash
sudo docker compose --env-file ../Day5-secrets.env config --quiet
```

The command completed without errors.

This confirmed that Docker Compose could parse the configuration and load the environment variables.

## 7. Building and Starting the Application

I built the custom Python image and started both services:

```bash
sudo docker compose --env-file ../Day5-secrets.env up -d --build
```

The command:

- Built the Flask application image.
- Created the default Docker network.
- Created the named volume.
- Started the MySQL container.
- Waited for MySQL to become healthy.
- Started the Flask application container.

I checked the container status:

```bash
sudo docker compose --env-file ../Day5-secrets.env ps
```

Both containers were running, and the MySQL container reported a healthy status.

## 8. Testing the Application

I opened:

http://localhost:5000

The browser displayed:

**Day 5: Python + MySQL + Docker**

**Flask application is running successfully!**

The database table displayed:

| ID | Topic | Message |
|---|---|---|
| 1 | Docker Compose | Flask successfully connected to MySQL! |

This confirmed that Flask could retrieve and display a record from MySQL.

## 9. Verifying the Database Directly

I entered the MySQL container:

```bash
sudo docker compose --env-file ../Day5-secrets.env exec database sh
```

Then I connected to the database using the container's environment variables:

```bash
mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"
```

I verified the databases:

```sql
SHOW DATABASES;
```

I checked the currently selected database:

```sql
SELECT DATABASE();
```

I listed its tables:

```sql
SHOW TABLES;
```

Finally, I retrieved the stored record:

```sql
SELECT * FROM challenge_data;
```

The record was present in MySQL, independently confirming that the application had successfully written data to the database.

## 10. Verifying Docker Networking

Docker Compose created a shared network named `day5_default`.

I checked whether the Flask container could resolve the MySQL service name:

```bash
sudo docker compose --env-file ../Day5-secrets.env exec app getent hosts database
```

The result was:

```text
172.18.0.2 database
```

This confirmed that Docker's internal DNS could resolve the MySQL service name.

I also inspected the network:

```bash
sudo docker network inspect day5_default
```

Both `day5-python-app` and `day5-database` appeared in the network's container list.

This demonstrated how Docker Compose allows services to communicate without relying on manually configured container IP addresses.

## 11. Inspecting the Named Volume

I listed Docker volumes:

```bash
sudo docker volume ls
```

I found the project volume:

`day5_db-data`

Then I inspected it:

```bash
sudo docker volume inspect day5_db-data
```

The inspection confirmed that the named volume existed and was managed by Docker.

## 12. Testing Data Persistence

This was one of the most important parts of the challenge.

I wanted to verify whether the MySQL data would survive after removing and recreating the containers.

First, I removed the containers and the default network:

```bash
sudo docker compose --env-file ../Day5-secrets.env down
```

I deliberately did not use `-v`.

This distinction is important because `docker compose down` preserves named volumes by default, while `docker compose down -v` also removes the project's named volumes.

I recreated the services:

```bash
sudo docker compose --env-file ../Day5-secrets.env up -d
```

After MySQL became healthy, I queried the database again:

```sql
SELECT * FROM challenge_data;
```

The original record was still present!

I also reopened the Flask application at `http://localhost:5000`.

It successfully displayed the same database record after container recreation.

This proved that the named volume preserved the MySQL data independently of the original container.

## 13. Key Lessons Learned

This project strengthened my practical understanding of:

- Building custom Docker images for Python applications.
- Managing Python dependencies.
- Running Flask and MySQL in separate containers.
- Orchestrating services with Docker Compose.
- Passing configuration through environment variables.
- Connecting services through Docker internal DNS.
- Using health checks to manage service readiness.
- Persisting database data with named volumes.
- Testing data persistence after container recreation.
- Verifying application behavior through browser and SQL tests.

## Conclusion

Day 5 helped me understand how to build and manage a real multi-container application.

I moved beyond running containers individually and learned how an application service communicates with a database service through Docker networking.

The most valuable part was testing data persistence by removing and recreating the containers and confirming that the original database record remained available.

This was a practical step in strengthening my Docker, Python, cloud infrastructure, and DevOps skills.

**Project:** KUZA DEV – 7 Days of Docker Challenge, AWS re/Start Cohort 15.

**Author:** Mary Awino