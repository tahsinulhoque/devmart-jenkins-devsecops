
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
        timeout(time: 40, unit: 'MINUTES')
        buildDiscarder(logRotator(
            numToKeepStr: '10',
            artifactNumToKeepStr: '5'
        ))
    }

    environment {
        DOCKER_JENKINS_CONTAINER = 'devmart-jenkins'
        NODE_IMAGE = 'node:22-alpine'
        PYTHON_IMAGE = 'python:3.12-slim'
        NEXT_TELEMETRY_DISABLED = '1'
        NODE_OPTIONS = '--max-old-space-size=1536'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checkout completed.'
            }
        }

        stage('Validate Project') {
            steps {
                sh '''
                    set -eu

                    echo "Validating DevMart project structure..."

                    test -f frontend/package.json
                    test -f frontend/package-lock.json
                    test -f backend/auth-service/requirements.txt
                    test -f backend/product-service/requirements.txt
                    test -f backend/order-service/requirements.txt

                    echo "Project validation passed."
                '''
            }
        }

        stage('Backend Syntax Check') {
            steps {
                sh '''
                    set -eu

                    echo "Running Python backend syntax validation..."

                    docker run --rm \
                      --volumes-from "$DOCKER_JENKINS_CONTAINER" \
                      -w "$WORKSPACE" \
                      "$PYTHON_IMAGE" \
                      python -c "
import ast
import pathlib

files = list(pathlib.Path('backend').rglob('*.py'))

print('Checking', len(files), 'Python files')

for file in files:
    ast.parse(file.read_text(encoding='utf-8'), filename=str(file))

print('Python syntax check passed.')
"
                '''
            }
        }

        stage('Auth Service Unit Tests') {
            steps {
                sh '''
                    set -eu

                    echo "Running Auth Service unit tests..."

                    docker run --rm \
                      --volumes-from "$DOCKER_JENKINS_CONTAINER" \
                      -e PYTHONPATH="$WORKSPACE/backend/auth-service" \
                      -w "$WORKSPACE/backend/auth-service" \
                      "$PYTHON_IMAGE" \
                      sh -c '
                        set -eu

                        pip install --no-cache-dir -r requirements.txt

                        pytest -v
                      '

                    echo "Auth Service unit tests passed."
                '''
            }
        }

        stage('Frontend Install and Build') {
            options {
                timeout(time: 25, unit: 'MINUTES')
            }

            steps {
                sh '''
                    set -eu

                    echo "Installing frontend dependencies and building Next.js..."

                    docker run --rm \
                      --volumes-from "$DOCKER_JENKINS_CONTAINER" \
                      -v npm_cache:/root/.npm \
                      -e NEXT_TELEMETRY_DISABLED="$NEXT_TELEMETRY_DISABLED" \
                      -e NODE_OPTIONS="$NODE_OPTIONS" \
                      -w "$WORKSPACE/frontend" \
                      "$NODE_IMAGE" \
                      sh -c '
                        set -eu

                        echo "Installing dependencies..."

                        npm ci \
                          --no-audit \
                          --no-fund \
                          --prefer-offline \
                          --maxsockets=2 \
                          --fetch-retries=5 \
                          --fetch-retry-mintimeout=5000 \
                          --fetch-timeout=300000

                        echo "Starting Next.js production build..."

                        npm run build

                        echo "Frontend production build passed."
                      '
                '''
            }
        }

        stage('SonarQube Analysis') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarQube') {
                        withEnv(["SCANNER_HOME=${scannerHome}"]) {
                            sh '''
                                set -eu

                                echo "Starting SonarQube analysis..."

                                "$SCANNER_HOME/bin/sonar-scanner" \
                                  -Dsonar.projectKey=DevMart \
                                  -Dsonar.projectName=DevMart \
                                  -Dsonar.sources=frontend,backend \
                                  -Dsonar.exclusions=**/node_modules/**,**/.next/** \
                                  -Dsonar.sourceEncoding=UTF-8

                                echo "SonarQube analysis completed."
                            '''
                        }
                    }
                }
            }
        }

        stage('OWASP Dependency-Check') {
            steps {
                script {
                    dependencyCheck(
                        odcInstallation: 'DP-Check',
                        additionalArguments: '''
                            --scan frontend/package-lock.json
                            --scan backend/auth-service/requirements.txt
                            --scan backend/product-service/requirements.txt
                            --scan backend/order-service/requirements.txt
                            --format HTML
                            --format XML
                            --out dependency-check-reports
                        '''
                    )

                    dependencyCheckPublisher(
                        pattern: 'dependency-check-reports/dependency-check-report.xml'
                    )

                    archiveArtifacts(
                        artifacts: 'dependency-check-reports/**',
                        allowEmptyArchive: false
                    )
                }
            }
        }
    }

    post {
        success {
            echo '''
            ========================================
                 DEVMART CI PIPELINE SUCCESSFUL
            ========================================
            Checkout:             PASSED
            Project Validation:   PASSED
            Backend Syntax:       PASSED
            Auth Unit Tests:      PASSED
            Frontend Build:       PASSED
            SonarQube Analysis:   COMPLETED
            OWASP Dependency:     COMPLETED
            ========================================
            '''
        }

        failure {
            echo 'DevMart pipeline failed. Check the failed stage in Console Output.'
        }

        aborted {
            echo 'DevMart pipeline was aborted or timed out.'
        }

        always {
            echo 'DevMart pipeline execution finished.'
        }
    }
}
