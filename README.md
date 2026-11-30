::: {align="center"}
# DevMart

### Secure CI/CD & DevSecOps Platform

**A cloud-native e-commerce platform evolving through containerization,
automated CI/CD, security scanning, Kubernetes orchestration, and
cloud-native operations.**

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?logo=github)](https://github.com/tahsinulhoque/devmart-jenkins-devsecops)
[![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-D24939?logo=jenkins)](https://www.jenkins.io/)
[![Docker](https://img.shields.io/badge/Containers-Docker-2496ED?logo=docker)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/Orchestration-Kubernetes-326CE5?logo=kubernetes)](https://kubernetes.io/)
:::

------------------------------------------------------------------------

## Project Overview

DevMart is a cloud-native e-commerce application and hands-on
DevOps/DevSecOps engineering project. It brings together a Next.js
frontend, FastAPI backend services, MySQL, Docker, Kubernetes manifests,
and a Jenkins-based CI/CD workflow.

The project is being developed in stages. The current focus is to
stabilize the local application and Jenkins CI pipeline, then introduce
automated code-quality checks, dependency and container security
scanning, image publishing, Kubernetes delivery, and observability.

> **Project status:** Active development. Components described as
> *planned*, *in progress*, or *not yet verified* are not represented as
> production-ready.

## Architecture

The diagram below is the project's implementation architecture and
roadmap. It replaces the previous text-based architecture sketch.

![DevMart CI/CD Architecture](screenshots/architecture.jpg)

*Architecture image: `screenshots/architecture.jpg`*

## Current Implementation Status

### Application foundation

-   Next.js frontend project structure is present.
-   FastAPI backend service structure includes Authentication, Product,
    and Order services.
-   MySQL is used for local persistence.
-   Docker Compose configuration is present for the application
    services.
-   Kubernetes manifest foundation is present in `k8s/`.
-   Authentication service foundation includes JWT-based authentication,
    password hashing, SQLAlchemy, and MySQL integration.

### Local DevOps environment

-   Jenkins is installed and accessible locally through Docker.
-   Required Jenkins plugins have been installed.
-   A root-level `Jenkinsfile` is present.
-   The initial Jenkins pipeline contains Checkout, Project Validation,
    Backend Syntax Check, Frontend Install and Build, and SonarQube
    Analysis stages.
-   SonarQube Community container is available locally, but browser
    connectivity and Jenkins analysis integration still require
    verification.

### Verification status

The Jenkins job has previous build attempts, including failed/aborted
runs. Therefore, the pipeline must not yet be described as fully
successful. The next milestone is to get a repeatable successful CI run
and verify the SonarQube analysis and Quality Gate.

## Technology Stack

  -----------------------------------------------------------------------
  Area                    Technology              Current status
  ----------------------- ----------------------- -----------------------
  Frontend                Next.js, TypeScript     Project structure
                                                  present; integration
                                                  verification pending

  Backend                 Python, FastAPI         Authentication,
                                                  Product, and Order
                                                  service directories
                                                  present

  ORM / Validation        SQLAlchemy, Pydantic    Used in backend
                                                  implementation

  Authentication          JWT, bcrypt, HTTP       Authentication
                          Bearer                  foundation implemented

  Database                MySQL 8                 Local container
                                                  configuration present

  Containers              Docker, Docker Compose  Local setup present

  CI/CD                   Jenkins, Jenkinsfile    Initial pipeline
                                                  implemented; successful
                                                  execution pending

  Code quality            SonarQube               Local service setup;
                                                  analysis integration
                                                  not yet verified

  Dependency scanning     OWASP Dependency-Check  Planned

  Security scanning       Trivy                   Planned

  Container registry      DockerHub (initial),    Publishing automation
                          Amazon ECR (future)     planned

  Orchestration           Kubernetes / Kind       Local cluster and
                                                  manifest foundation
                                                  present

  Cloud platform          AWS, Amazon EKS         Planned

  Infrastructure as Code  Terraform               Planned

  GitOps                  Argo CD                 Planned

  Monitoring              Prometheus, Grafana     Planned for this
                                                  project
  -----------------------------------------------------------------------

## Repository Structure

``` text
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

The repository may evolve as services and deployment manifests are
completed. Check the working tree for the exact files and paths before
applying commands.

## Run Locally with Docker Compose

Run commands from the repository root.

### 1. Configure environment variables

Create a local `.env` file based on the variables referenced by
`docker-compose.yml`. Use local-only credentials and do not commit the
`.env` file.

The Compose configuration currently references values for MySQL, service
database connections, and authentication settings, including:

``` env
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

Use the exact variable names and values required by the current Compose
file and service code.

### 2. Start application services

``` bash
docker compose up --build -d
```

### 3. Check service status

``` bash
docker compose ps
```

### 4. Follow logs

``` bash
docker compose logs -f
```

### 5. Stop the Compose stack

``` bash
docker compose down
```

`docker compose down` removes the Compose containers and network, but
does not remove named volumes unless the `-v` option is explicitly
supplied. Do not use `-v` if you need to preserve local database data.

## Jenkins CI Pipeline

The root-level `Jenkinsfile` currently defines these initial stages:

1.  **Checkout** --- checks out the configured SCM revision.
2.  **Validate Project** --- checks for the expected frontend and
    backend dependency files.
3.  **Backend Syntax Check** --- parses Python files to detect syntax
    errors.
4.  **Frontend Install and Build** --- installs locked dependencies with
    `npm ci` and runs the production build.
5.  **SonarQube Analysis** --- invokes the configured SonarScanner
    against the frontend and backend source directories.

### Jenkins local access

When the Jenkins container is running and port `8080` is published:

-   Jenkins dashboard: <http://localhost:8080>

The Jenkinsfile expects a Jenkins tool installation named `SonarScanner`
and a SonarQube server configuration named `SonarQube`. These names must
match the configuration in **Manage Jenkins → Tools** and **Manage
Jenkins → System**.

The SonarQube URL configured in Jenkins must be reachable from inside
the Jenkins container. `localhost` inside a container refers to that
same container, not the Windows host or another container. Use a shared
Docker network and the SonarQube container/service name where
appropriate.

### CI pipeline work remaining

-   Verify Jenkins SCM checkout and repository trigger/webhook.
-   Stabilize the frontend build stage and resolve any build failures.
-   Add repeatable backend and frontend automated tests.
-   Verify SonarQube connectivity from Jenkins.
-   Run SonarQube analysis successfully.
-   Add and verify SonarQube Quality Gate enforcement.
-   Archive build and test reports.

## DevSecOps Implementation Plan

After the baseline CI pipeline is stable, add security controls in this
order:

  ---------------------------------------------------------------------------------
  Stage                      Tool               Intended outcome  Status
  -------------------------- ------------------ ----------------- -----------------
  Static code analysis       SonarQube          Analyze code and  Integration
                                                enforce a Quality verification
                                                Gate              pending

  Dependency analysis        OWASP              Identify          Planned
                             Dependency-Check   vulnerable        
                                                dependencies and  
                                                publish a report  

  Filesystem/configuration   Trivy              Detect            Planned
  scan                                          vulnerabilities   
                                                and configuration 
                                                issues            

  Image build                Docker             Build versioned   Planned in CI
                                                images for        
                                                validated         
                                                services          

  Container image scan       Trivy              Scan built images Planned
                                                before            
                                                publication       

  Image publication          DockerHub          Publish versioned Planned
                                                images for the    
                                                initial workflow  

  Cloud registry             Amazon ECR         Store release     Future phase
                                                images for AWS    
                                                deployment        
  ---------------------------------------------------------------------------------

Start new scanners in report-only mode where appropriate. Review the
findings and define severity thresholds before making scans blocking
pipeline gates. Keep credentials in Jenkins Credentials; never hard-code
tokens, passwords, or AWS keys in the Jenkinsfile.

## Kubernetes Deployment

The repository contains a local Kubernetes manifest foundation under
`k8s/`. The next deployment work is to validate the manifests and deploy
the application to a local Kubernetes cluster.

Planned activities:

-   Validate namespace, ConfigMap, Secret, storage, and workload
    manifests.
-   Confirm service names, ports, environment variables, and image
    references.
-   Deploy the required backend and frontend workloads.
-   Configure Kubernetes Services and NGINX Ingress.
-   Verify pod readiness, application endpoints, and logs.
-   Add resource requests/limits, health probes, and rollback
    procedures.

Example inspection commands:

``` bash
kubectl get nodes
kubectl get pods -A
kubectl get deployments -n devmart
kubectl get services -n devmart
kubectl get ingress -n devmart
```

Apply manifests only after checking their actual paths and contents. Do
not commit real credentials or unencrypted secret values to Git.

## AWS, GitOps, and Observability Roadmap

### AWS deployment

The intended cloud direction is Amazon ECR and Amazon EKS, with
Terraform for infrastructure provisioning. The production database
option to evaluate is Amazon RDS for MySQL.

Planned work includes VPC and subnet design, IAM roles, ECR
repositories, EKS cluster provisioning, secure image publishing,
ingress/load balancing, TLS, backup, and cost controls.

### GitOps with Argo CD

Argo CD is planned for Kubernetes delivery. The intended responsibility
split is:

-   **Jenkins:** test, analyze, scan, build, publish images, and update
    deployment configuration.
-   **Git:** store the desired Kubernetes configuration and image
    versions.
-   **Argo CD:** synchronize the desired configuration to the target
    cluster.
-   **Kubernetes:** run the application workloads.

Avoid having Jenkins and Argo CD compete to manage the same deployment
resources.

### Monitoring

Prometheus and Grafana are planned for metrics collection and
dashboards. Additional components such as Node Exporter,
kube-state-metrics, Alertmanager, and CloudWatch may be introduced as
the deployment environment matures.

Monitoring is complete only after targets, metrics, dashboards, and
alerts have been tested.

## Roadmap

-   [x] Establish the GitHub repository and project structure.
-   [x] Create the FastAPI authentication foundation.
-   [x] Configure JWT authentication and password hashing.
-   [x] Configure local MySQL and Docker Compose foundation.
-   [x] Add a local Kubernetes manifest foundation.
-   [x] Install Jenkins and required plugins locally.
-   [x] Add the initial root-level Jenkinsfile.
-   [ ] Stabilize Jenkins checkout, validation, and build stages.
-   [ ] Complete and verify frontend/backend integration and application
    tests.
-   [ ] Verify Jenkins-to-SonarQube connectivity and analysis.
-   [ ] Add SonarQube Quality Gate enforcement.
-   [ ] Integrate OWASP Dependency-Check.
-   [ ] Integrate Trivy filesystem/configuration scanning.
-   [ ] Build and scan Docker images in Jenkins.
-   [ ] Publish versioned images to DockerHub.
-   [ ] Complete local Kubernetes deployment and validation.
-   [ ] Provision AWS infrastructure with Terraform.
-   [ ] Configure Amazon ECR and Amazon EKS.
-   [ ] Integrate Argo CD GitOps delivery.
-   [ ] Configure Prometheus, Grafana, and alerting.
-   [ ] Complete end-to-end verification and update evidence.

## Security and Operations Notes

-   Keep `.env` files, passwords, JWT secrets, access tokens, and cloud
    credentials out of Git.
-   Use Jenkins Credentials and least-privilege access.
-   Prefer immutable/versioned image tags for releases.
-   Review Kubernetes Secret handling; Base64 encoding is not
    encryption.
-   Back up persistent data before destructive operations.
-   Check Docker volumes before deleting containers or pruning
    resources.
-   Monitor CPU and memory usage when running Jenkins, SonarQube,
    databases, and Kubernetes together on a development laptop.
-   Mark a feature complete only after it has been run and verified.

## Troubleshooting and Useful Commands

``` bash
# Git
git status
git log -5 --oneline

# Docker
docker ps -a
docker stats
docker system df

# Compose
docker compose ps
docker compose logs -f

# Kubernetes
kubectl get nodes
kubectl get pods -A
kubectl get events -A
```

## Author

**Md. Tahsinul Hoque Siddiki**\
Computer Science Graduate \| DevOps & Cloud Enthusiast

-   GitHub: [tahsinulhoque](https://github.com/tahsinulhoque)
-   LinkedIn:
    [tahsinulhoque](https://www.linkedin.com/in/tahsinulhoque/)
-   Portfolio:
    [tahsinulhoque.netlify.app](https://tahsinulhoque.netlify.app/)

------------------------------------------------------------------------

::: {align="center"}
**DevMart --- Build securely. Deliver reliably. Learn continuously.**
:::
