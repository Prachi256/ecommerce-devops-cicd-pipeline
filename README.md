# Ecommerce DevOps CI/CD Pipeline
## Docker Containerization

### 1. Why Docker?

Docker is used to package applications and their dependencies into containers. It provides a consistent environment and simplifies application deployment across different systems.

### 2. Dockerfiles Created

Created separate Dockerfiles for the frontend and backend.

**Backend Dockerfile**
- Base image: Python 3.12-slim
- Installed dependencies using requirements.txt.
- Copied backend application files.
- Exposed port 5000.
- Started the Flask application.

**Frontend Dockerfile**
- Base image: Nginx Alpine.
- Copied HTML, CSS and JavaScript files into the Nginx web directory.
- Exposed port 80.

### 3. Docker Compose

Created `docker-compose.yml` to manage three services:

| Service | Technology | Port Mapping |
|---|---|---|
| Frontend | Nginx | 5500:80 |
| Backend | Python Flask | 5001:5000 |
| Database | MySQL 8.0 | 3307:3306 |

### 4. Docker Compose Features Used

- **Build:** Builds frontend and backend images.
- **Ports:** Maps host ports to container ports.
- **Environment variables:** Configures database connectivity.
- **Depends_on:** Controls service startup dependencies.
- **Healthcheck:** Checks MySQL readiness.
- **Volumes:** Persists MySQL data.
- **Restart policy:** Restarts backend and database containers.

### 5. Docker Commands Used

```bash
docker images
docker ps
docker build
docker run
docker compose up -d --build
docker compose ps
docker compose logs
docker compose down
```

### 6. Application Verification

Verified:
- Frontend accessible on http://localhost:5500
- Backend health endpoint returns healthy status.
- Products API returns four products.
- Frontend and backend communicate successfully.
- Add to Cart functionality works.

### 7. Result

Successfully containerized the ShopEase frontend, backend and MySQL database using Docker and Docker Compose. All three services are running locally and communicating through the Docker Compose network.