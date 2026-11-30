# DevMart

### Cloud-Native E-Commerce Platform | CI/CD & DevSecOps

A cloud-native e-commerce platform built with Next.js, FastAPI, MySQL, Docker, and Jenkins. The project focuses on implementing an automated CI/CD pipeline with code quality analysis, security scanning, container image publishing, Kubernetes deployment, and monitoring.

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?logo=github)](https://github.com/tahsinulhoque/devmart-jenkins-devsecops)
[![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-D24939?logo=jenkins)](https://www.jenkins.io/)
[![Docker](https://img.shields.io/badge/Containerization-Docker-2496ED?logo=docker)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/Orchestration-Kubernetes-326CE5?logo=kubernetes)](https://kubernetes.io/)

---

## Project Overview

DevMart is a cloud-native e-commerce application and DevOps/DevSecOps engineering project designed to demonstrate the implementation of an automated software delivery workflow.

The application consists of a Next.js frontend, FastAPI-based backend microservices, and a MySQL database. Docker provides containerization, while Jenkins is used to automate the CI/CD workflow.

The implementation follows a staged approach:

**Source Code → Build & Test → Code Quality → Security Scanning → Build & Push → Deploy → Monitor**

The project is currently focused on completing the local Jenkins CI/CD pipeline and progressively integrating security scanning, container registry publishing, Kubernetes deployment, and monitoring.

## Architecture

The following diagram represents the implementation architecture and project roadmap.

![DevMart CI/CD Architecture](screenshots/architecture.jpg)

## Implementation Status

### Completed Work

| Area | Implementation | Status |
|---|---|---|
| Source Code | GitHub repository and project structure | Completed |
| Frontend | Next.js application structure | Completed |
| Backend | FastAPI Auth, Product, and Order service structure | Implemented |
| Database | MySQL 8 local database configuration | Completed |
| Containerization | Docker and Docker Compose foundation | Completed |
| Kubernetes | Initial local Kubernetes manifests | Foundation |
| Jenkins | Local Jenkins installation and configuration | Completed |
| Jenkins Plugins | Required plugins installation | Completed |
| Jenkins Pipeline | Checkout and project validation | Verified |
| Backend Check | Python syntax validation | Verified |
| Frontend Build | Dependency installation and production build | Verified |
| SonarQube | Jenkins integration and code analysis | Verified |

### Pipeline Verification

The Jenkins pipeline successfully completed all six stages in **Build #30 on December 1, 2026**.

| Pipeline Stage | Result |
|---|---|
| Checkout | Passed |
| Validate Project | Passed |
| Backend Syntax Check | Passed |
| Frontend Install and Build | Passed |
| SonarQube Analysis | Passed |
| Declarative Post Actions | Passed |

**Latest verified result:** Build #30 — Successful.

The current pipeline verifies Python syntax and the Next.js production build. Full automated unit and integration testing, and SonarQube Quality Gate enforcement, remain part of the implementation roadmap.

### Remaining Work

| Area | Planned Implementation | Status |
|---|---|---|
| Testing | Backend and frontend automated tests | Pending |
| Code Quality | SonarQube Quality Gate enforcement | Pending |
| Dependency Security | OWASP Dependency-Check integration | Planned |
| Container Security | Trivy filesystem and Docker image scanning | Planned |
| Container Registry | Docker image build and tagging | Planned |
| Image Publishing | Push versioned images to DockerHub | Planned |
| Deployment | Local Kubernetes deployment | Planned |
| Ingress | NGINX Ingress configuration | Planned |
| Monitoring | Prometheus metrics collection | Planned |
| Visualization | Grafana dashboards | Planned |
| Notifications | Slack build notifications | Planned |
| Notifications | Email pipeline status | Planned |

**Future direction:** Amazon ECR is considered a future container registry option. The current implementation targets DockerHub and local Kubernetes deployment.

## Technology Stack

| Category | Technologies |
|---|---|
| Frontend | Next.js, TypeScript |
| Backend | Python, FastAPI |
| Database | MySQL 8 |
| ORM | SQLAlchemy |
| Authentication | JWT, bcrypt |
| Containerization | Docker, Docker Compose |
| CI/CD | Jenkins, Jenkinsfile |
| Code Quality | SonarQube |
| Dependency Scanning | OWASP Dependency-Check |
| Container Security | Trivy |
| Container Registry | DockerHub |
| Orchestration | Kubernetes |
| Ingress | NGINX Ingress |
| Monitoring | Prometheus, Grafana |
| Version Control | Git, GitHub |

## Repository Structure

```text
devmart-jenkins-devsecops/
├── backend/
│   ├── auth-service/
│   ├── product-service/
│   └── order-service/
├── frontend/
├── docs/
├── jenkins/
├── k8s/
├── screenshots/
│   └── architecture.jpg
├── docker-compose.yml
├── Jenkinsfile
├── .gitignore
└── README.md
```

## Run Locally with Docker Compose

Run the following commands from the repository root.

### 1. Configure Environment Variables

Create a local `.env` file using the variables referenced by the Docker Compose configuration.

Example variable names:

```env
MYSQL_ROOT_PASSWORD=

AUTH_MYSQL_DATABASE=
AUTH_MYSQL_HOST=
AUTH_MYSQL_PORT=
AUTH_MYSQL_USER=
AUTH_MYSQL_PASSWORD=

PRODUCT_MYSQL_HOST=
PRODUCT_MYSQL_PORT=
PRODUCT_MYSQL_DATABASE=
PRODUCT_MYSQL_USER=
PRODUCT_MYSQL_PASSWORD=

ORDER_MYSQL_HOST=
ORDER_MYSQL_PORT=
ORDER_MYSQL_DATABASE=
ORDER_MYSQL_USER=
ORDER_MYSQL_PASSWORD=

SECRET_KEY=
ALGORITHM=
ACCESS_TOKEN_EXPIRE_MINUTES=
```

Use the exact values required by the current application configuration. Do not commit `.env` files or real credentials.

### 2. Start Application Services

```bash
docker compose up --build -d
```

### 3. Check Service Status

```bash
docker compose ps
```

### 4. View Application Logs

```bash
docker compose logs -f
```

### 5. Stop Application Services

```bash
docker compose down
```

Note: Avoid the `-v` option when stopping services if you need to preserve named database volumes.

## Jenkins CI/CD Pipeline

Jenkins is used to automate the project's continuous integration workflow.

### Current Pipeline Stages

| Stage | Description |
|---|---|
| Checkout | Retrieves the source code from GitHub |
| Validate Project | Checks the expected frontend and backend project files |
| Backend Syntax Check | Validates Python source files |
| Frontend Install and Build | Installs dependencies and runs the Next.js production build |
| SonarQube Analysis | Performs static code analysis on frontend and backend source code |
| Post Actions | Executes pipeline post-build actions |

### Jenkins Configuration

- **Jenkins Dashboard:** http://localhost:8080
- **Jenkins Job:** `DevMart-CI-CD`
- **SonarQube Server Name:** `SonarQube`
- **SonarScanner Tool Name:** `SonarScanner`
- **SonarQube URL:** http://localhost:9000

The Jenkins container uses Docker CLI and a mounted Docker socket to execute container-based pipeline operations.

The SonarQube service is accessed from Jenkins through the shared Docker network.

## DevSecOps Implementation Roadmap

The following stages represent the planned CI/CD and security workflow.

| Pipeline Stage | Tool | Objective | Status |
|---|---|---|---|
| Source Code Management | GitHub | Maintain application source code | Completed |
| CI/CD Automation | Jenkins | Automate pipeline execution | Working |
| Build & Test | Docker, Node.js, Python | Build and validate application components | Partial |
| Code Quality | SonarQube | Analyze code and enforce Quality Gate | Analysis verified; Gate pending |
| Dependency Scanning | OWASP Dependency-Check | Identify vulnerable dependencies | Planned |
| Container Security | Trivy | Scan filesystem and container images | Planned |
| Image Build | Docker | Build application container images | Planned |
| Image Publishing | DockerHub | Publish versioned container images | Planned |
| Deployment | Kubernetes | Deploy application services locally | Planned |
| Ingress | NGINX Ingress | Route application traffic | Planned |
| Monitoring | Prometheus | Collect application and infrastructure metrics | Planned |
| Visualization | Grafana | Visualize monitoring metrics | Planned |
| Notifications | Slack, Email | Report pipeline build status | Planned |

## Kubernetes Deployment

The repository contains an initial Kubernetes manifest foundation under `k8s/`.

The planned deployment workflow includes:

- Preparing the local Kubernetes environment.
- Validating application deployment manifests.
- Deploying frontend and backend services.
- Configuring Kubernetes Services.
- Configuring NGINX Ingress.
- Verifying application availability.

Example inspection commands:

```bash
kubectl get nodes
kubectl get pods -A
kubectl get deployments -n devmart
kubectl get services -n devmart
kubectl get ingress -n devmart
```

## Monitoring

Prometheus and Grafana are planned for the monitoring phase.

| Tool | Responsibility |
|---|---|
| Prometheus | Metrics collection |
| Grafana | Metrics visualization and dashboards |

Monitoring integration will be completed after the Kubernetes deployment phase.

## Security Practices

- Keep application credentials and environment files out of Git.
- Store Jenkins credentials in Jenkins Credentials.
- Avoid hardcoding tokens, passwords, and secrets in pipeline scripts.
- Use versioned Docker image tags.
- Review security scan reports before allowing images to proceed through the pipeline.
- Preserve persistent application data when managing Docker containers and volumes.

## Author

**Md. Tahsinul Hoque Siddiki**

DevOps & Cloud Engineer

- **GitHub:** [github.com/tahsinulhoque](https://github.com/tahsinulhoque)
- **LinkedIn:** [linkedin.com/in/tahsinulhoque](https://www.linkedin.com/in/tahsinulhoque/)
- **Portfolio:** [tahsinulhoque.netlify.app](https://tahsinulhoque.netlify.app/)

---

**DevMart — Build. Secure. Deploy. Monitor.**