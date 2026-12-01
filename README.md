# Day 5: Build a Real Python Application with Docker

A containerized Python web application built with **Flask, MySQL, and Docker Compose** as part of the KUZA DEV 7 Days of Docker Challenge – AWS re/Start Cohort 15.

## Project Overview

This project demonstrates how to build and run a Python web application that communicates with a separate MySQL database container.

The Flask application connects to MySQL through Docker Compose's internal network, creates a database table, inserts sample data, and retrieves records for display in a web browser.

The project also demonstrates how Docker named volumes preserve database data even when containers are removed and recreated.

## Technologies Used

- Python 3.12
- Flask
- MySQL 8
- MySQL Connector for Python
- Docker
- Docker Compose
- Linux (Ubuntu on WSL)

## Architecture

The project uses two separate containers:

1. **Python application container:** Runs the Flask web application on port 5000.
2. **MySQL database container:** Stores application data using a Docker named volume.

Docker Compose manages the containers and connects them through a shared bridge network.

```text
                 Web Browser
                      |
                  localhost
                   :5000
                      |
                      v
              Flask Application
               (day5-python-app)
                      |
               Docker Network
                      |
             Service name: database
                      |
                      v
                MySQL Database
                (day5-database)
                      |
                      v
               Named Volume
                 db-data
```

## Project Structure

```text
Day5/
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .gitignore
├── README.md
├── research.md
├── reflection.md
├── blog.md
└── screenshots/
    ├── 01-app-py-code.png
    ├── 02-dockerfile.png
    ├── 03-docker-compose.png
    ├── 04-docker-build.png
    ├── 05-browser-database.png
    ├── 06-database-query.png
    ├── 07-docker-network.png
    ├── 08-docker-volume.png
    ├── 09-volume-persistence.png
    └── 10-browser-after-recreation.png
```

The environment file containing database credentials is stored outside the project directory and is not included in this repository.

## Application Features

- Flask web application served on port 5000.
- MySQL database running in a separate container.
- Database connection configured through environment variables.
- Automatic creation of the `challenge_data` table.
- Sample record insertion and retrieval.
- HTML table displaying records retrieved from MySQL.
- Docker Compose service-name networking.
- MySQL health check before starting the application.
- Named volume for persistent database storage.

## Setup and Installation

### Prerequisites

Install:

- Docker Engine
- Docker Compose plugin
- Git

### 1. Clone the repository

```bash
git clone https://github.com/MaryAwino/docker-day-5-python-mysql-challenge.git
cd docker-day-5-python-mysql-challenge
```

### 2. Create the environment file

Create a file named `Day5-secrets.env` one directory above the project folder, or create your own environment file and update the Compose command accordingly.

Example variables:

```env
MYSQL_ROOT_PASSWORD=your_root_password
DB_NAME=day5_db
DB_USER=mary
DB_PASSWORD=your_database_password
```

Use strong passwords. Never commit real credentials to GitHub.

### 3. Build and start the containers

```bash
sudo docker compose --env-file ../Day5-secrets.env up -d --build
```

### 4. Check container status

```bash
sudo docker compose --env-file ../Day5-secrets.env ps
```

The expected result is a running Flask application container and a healthy MySQL container.

### 5. Open the application

Visit:

http://localhost:5000

The browser displays the Flask application and the sample record retrieved from MySQL.

## Database Configuration

The Flask application uses these environment variables:

| Variable | Purpose |
|---|---|
| `DB_HOST` | MySQL Compose service name (`database`) |
| `DB_USER` | Database username |
| `DB_PASSWORD` | Database password |
| `DB_NAME` | Database name |

The application connects to MySQL using the service name `database`, rather than `localhost`.

## Data Persistence

The MySQL database uses a Docker named volume:

```yaml
volumes:
  - db-data:/var/lib/mysql
```

This ensures that database files are stored independently of the MySQL container lifecycle.

I tested persistence by:

1. Creating and retrieving a sample database record.
2. Removing the containers using `docker compose down`.
3. Recreating the containers using `docker compose up -d`.
4. Querying MySQL again.
5. Confirming that the original record was still present.

The test demonstrated that the named volume successfully preserved the database data.

**Important:** Running `docker compose down -v` removes the named volume and its stored data. Do not use it when you want to preserve the database.

## Screenshots and Evidence

### 1. Application and Docker configuration

![Flask application code](screenshots/01-app-py-code.png)

![Dockerfile](screenshots/02-dockerfile.png)

![Docker Compose configuration](screenshots/03-docker-compose.png)

### 2. Build and application execution

![Docker image build](screenshots/04-docker-build.png)

![Application displaying database records](screenshots/05-browser-database.png)

### 3. Database and networking verification

![MySQL database query](screenshots/06-database-query.png)

![Docker network inspection](screenshots/07-docker-network.png)

![Docker named volume inspection](screenshots/08-docker-volume.png)

### 4. Persistence testing

![Database record after container recreation](screenshots/09-volume-persistence.png)

![Flask application after container recreation](screenshots/10-browser-after-recreation.png)

### 5. Project structure and running containers

![Day 5 project folder and files](screenshots/11-project-folder-and-files.png)

![Both Flask and MySQL containers running](screenshots/12-both-containers-running.png)
## Useful Docker Commands

| Command | Purpose |
|---|---|
| `docker compose up -d --build` | Build and start services |
| `docker compose ps` | Check container status |
| `docker compose logs` | View service logs |
| `docker compose exec database sh` | Open a shell in MySQL container |
| `docker network inspect day5_default` | Inspect the Docker network |
| `docker volume ls` | List Docker volumes |
| `docker compose down` | Remove containers and network while preserving named volumes by default |

For this project, include `--env-file ../Day5-secrets.env` in Compose commands when running them from the project directory.

## Learning Outcomes

Through this challenge, I gained practical experience in:

- Building a custom Docker image for a Python application.
- Writing a Dockerfile and managing Python dependencies.
- Running Flask and MySQL in separate containers.
- Configuring multi-container applications with Docker Compose.
- Passing configuration through environment variables.
- Connecting containers using Docker service-name DNS.
- Using health checks to manage service startup dependencies.
- Managing persistent database storage with named volumes.
- Testing data persistence after container recreation.
- Verifying database records directly with SQL.

## Author

**Mary Awino**

Cloud Engineer | Aspiring DevOps Engineer

GitHub: [MaryAwino](https://github.com/MaryAwino)