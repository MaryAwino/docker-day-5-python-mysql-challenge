# Day 5: Research and Technical Questions

## 1. What is Flask, and why is it suitable for this project?

Flask is a lightweight Python web framework used to build web applications and APIs.

It provides tools for defining URL routes, handling HTTP requests, and returning responses to users.

Flask is suitable for this project because:

- It is lightweight and easy to get started with.
- It allows developers to build web applications using Python.
- It has a simple routing system.
- It supports integration with databases such as MySQL.
- It works well in Docker containers.

In this project, Flask handles requests from the browser, connects to the MySQL database, retrieves records, and displays them in an HTML table.

## 2. What is requirements.txt, and why is it important?

`requirements.txt` is a Python file that lists the external packages and dependencies required by an application.

This project uses:

```text
Flask
mysql-connector-python
```

- **Flask:** Provides the web framework for the application.
- **mysql-connector-python:** Allows the Python application to connect to MySQL.

The Dockerfile uses:

```dockerfile
RUN pip install --no-cache-dir -r requirements.txt
```

This installs the dependencies inside the Docker image.

Using `requirements.txt` makes dependency installation easier to reproduce across different development environments.

## 3. What is a Dockerfile?

A Dockerfile is a text file containing instructions that Docker uses to build a custom image.

It defines the base image, working directory, application files, dependencies, exposed port, and startup command.

In this project, the Dockerfile builds a custom image containing:

- Python 3.12.
- Flask and MySQL Connector dependencies.
- The Flask application code.

This allows the application to run consistently inside a container without requiring Python and its dependencies to be installed directly on the host machine.

## 4. What is the difference between an image and build in Docker Compose?

An **image** refers to a Docker image that is already available locally or can be downloaded from a registry.

Example:

```yaml
image: mysql:8
```

This tells Docker Compose to use the MySQL 8 image.

**Build** tells Docker Compose to build a custom image using a Dockerfile.

Example:

```yaml
build: .
```

The dot (`.`) represents the current project directory, which contains the Dockerfile.

In this project:

- The Flask application uses `build: .` because it requires a custom image.
- The MySQL service uses `image: mysql:8` because an official MySQL image is available.

## 5. Explain the purpose of app.py.

`app.py` contains the Python code responsible for running the Flask web application and communicating with MySQL.

The application performs the following operations:

1. Imports the required Python modules.
2. Creates a Flask application instance.
3. Reads database configuration from environment variables.
4. Establishes a connection to MySQL.
5. Creates the `challenge_data` table if it does not exist.
6. Inserts a sample record.
7. Retrieves records using an SQL SELECT statement.
8. Displays the retrieved records in an HTML table.
9. Handles MySQL database errors.

### Important sections of the application

**Importing dependencies**

```python
import os
from flask import Flask
import mysql.connector
from mysql.connector import Error
```

- `os` provides access to environment variables.
- `time` is a Python time-related module.
- `Flask` creates the web application.
- `mysql.connector` provides MySQL connectivity.
- `Error` allows the application to handle MySQL errors.

**Creating the Flask application**

```python
app = Flask(__name__)
```

This creates the Flask application instance.

**Reading environment variables**

```python
DB_HOST = os.environ.get("DB_HOST", "database")
DB_USER = os.environ.get("DB_USER", "mary")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
DB_NAME = os.environ.get("DB_NAME", "day5_db")
```

These variables provide the database connection settings.

Using environment variables avoids hardcoding database credentials in the application source code.

**Connecting to MySQL**

```python
connection = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
```

This establishes a connection to the MySQL database using the supplied configuration.

The hostname is `database`, which is the MySQL service name defined in Docker Compose.

**Creating the database table**

```sql
CREATE TABLE IF NOT EXISTS challenge_data (
    id INT PRIMARY KEY,
    topic VARCHAR(100),
    message VARCHAR(255)
)
```

This creates a table named `challenge_data` if it does not already exist.

The table contains three columns:

- `id`: A unique integer identifier.
- `topic`: Stores the topic.
- `message`: Stores the message.

**Inserting sample data**

The application uses an SQL INSERT statement with `ON DUPLICATE KEY UPDATE`.

This inserts the sample record if its ID does not exist. If the same ID already exists, the record is updated instead of creating a duplicate.

**Retrieving records**

```python
cursor.execute(
    "SELECT id, topic, message FROM challenge_data"
)

return cursor.fetchall()
```

The SELECT statement retrieves the records, while `fetchall()` returns all retrieved rows.

**Defining the browser route**

```python
@app.route("/")
def home():
```

This defines the application's home page.

When a user visits `http://localhost:5000`, Flask executes the `home()` function.

The function retrieves the database records and displays them in an HTML table.

**Starting the Flask server**

```python
app.run(host="0.0.0.0", port=5000)
```

- `0.0.0.0` allows the application to listen on all network interfaces inside its container.
- `5000` is the port on which Flask listens.

This allows Docker to publish the application to the host machine through port mapping.

## 6. Explain the Dockerfile instructions used in this project.

The Dockerfile contains the following instructions:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
```

| Instruction | Explanation |
|---|---|
| `FROM` | Selects the base image. Here, it is Python 3.12 Slim. |
| `WORKDIR` | Sets the working directory inside the container. |
| `COPY` | Copies files from the build context into the image. |
| `RUN` | Executes commands during image construction. |
| `EXPOSE` | Documents the port used by the application. |
| `CMD` | Defines the default command that starts the application. |

The `--no-cache-dir` option prevents pip from retaining its download cache in the image, helping reduce image size.

The dependency file is copied and installed before `app.py`. This helps Docker reuse the dependency-installation layer when only application code changes.

## 7. What are environment variables, and why are they used?

Environment variables are configuration values provided to an application through its execution environment.

They are useful because they allow configuration to be changed without modifying application source code.

This project uses:

- `MYSQL_ROOT_PASSWORD`
- `MYSQL_DATABASE`
- `MYSQL_USER`
- `MYSQL_PASSWORD`
- `DB_HOST`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

Docker Compose passes these values to the appropriate containers.

The database credentials are stored in a separate environment file outside the project directory.

This reduces the risk of accidentally publishing passwords to GitHub.

Environment variables are useful for configuration, but they are not a complete production secrets-management solution.

## 8. What is a Docker volume, and why is it important?

A Docker volume is a storage mechanism managed by Docker that allows data to exist independently of a container's lifecycle.

Containers can be removed and recreated, but data stored in a named volume can remain available.

This project uses:

```yaml
volumes:
  - db-data:/var/lib/mysql
```

The `db-data` named volume is mounted at `/var/lib/mysql`, which is where MySQL stores its database files.

Docker Compose creates a project-scoped volume named `day5_db-data`.

I verified persistence by removing and recreating the containers without deleting the volume.

After recreation, the original database record was still available.

This demonstrated the importance of persistent storage for stateful applications such as databases.

## 9. How do Docker containers communicate over a network?

Docker Compose automatically creates a default network for the services in a Compose project.

Containers attached to the same network can communicate using their service names.

In this project, the Flask application connects to MySQL using:

```python
DB_HOST = os.environ.get("DB_HOST", "database")
```

The Compose file defines the MySQL service as:

```yaml
database:
  image: mysql:8
```

Docker's internal DNS resolves `database` to the MySQL container's internal IP address.

I verified this using:

```bash
sudo docker compose --env-file ../Day5-secrets.env exec app getent hosts database
```

The command returned:

```text
172.18.0.2 database
```

This confirmed that the Flask container could resolve the MySQL service name.

The two containers also appeared together when inspecting the `day5_default` Docker network.

## 10. What is the difference between docker stop and docker compose down?

These commands have different effects on containers and other Docker resources.

### docker stop

```bash
sudo docker stop day5-python-app
```

Stops a running container but does not remove it.

The stopped container remains available and can be started again.

### docker compose down

```bash
sudo docker compose --env-file ../Day5-secrets.env down
```

Stops and removes the Compose project's containers and default network.

By default, it does not remove named volumes.

### Important distinction

| Command | Stops containers | Removes containers | Removes default network | Removes named volumes |
|---|---|---|---|---|
| `docker stop` | Yes | No | No | No |
| `docker compose stop` | Yes | No | No | No |
| `docker compose down` | Yes | Yes | Yes | No |
| `docker compose down -v` | Yes | Yes | Yes | Yes |

In this challenge, I used `docker compose down` without `-v`, then recreated the services.

The database record remained available because the named volume was preserved.

## 11. Why use depends_on with a health check?

The MySQL database may take some time to initialize when its container starts.

Simply starting the database container does not always mean that MySQL is ready to accept connections.

The Compose file uses a health check and:

```yaml
depends_on:
  database:
    condition: service_healthy
```

The health check runs `mysqladmin ping` to test whether MySQL is responding.

The Flask application is then started after the database service becomes healthy.

This improves startup reliability by checking database readiness rather than relying only on container startup order.

## Conclusion

This challenge provided practical experience with containerizing a Python application and connecting it to a separate MySQL database.

I learned how Dockerfiles build custom images, how Docker Compose manages multiple services, how environment variables configure applications, how containers communicate over internal networks, and how named volumes protect persistent data.

The most valuable verification was removing and recreating the containers and confirming that the original MySQL record remained available.