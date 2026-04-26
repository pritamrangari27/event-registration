pipeline {
    agent any

    environment {
        IMAGE_NAME = "event-registration"
        IMAGE_TAG  = "build-${BUILD_NUMBER}"
        CONTAINER_NAME = "event-app-test"
        APP_PORT = "7001"
    }

    stages {

        stage('Checkout') {
            steps {
                echo '=== Pulling code from GitHub ==='
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo '=== Building Docker image ==='
                sh "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} ."
                sh "docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${IMAGE_NAME}:latest"
            }
        }

        stage('Run Container') {
            steps {
                echo '=== Starting app container for tests ==='
                sh """
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        -p ${APP_PORT}:5000 \
                        ${IMAGE_NAME}:${IMAGE_TAG}
                    sleep 3
                """
            }
        }

        stage('Run Tests') {
            steps {
                echo '=== Running pytest inside container ==='
                sh "docker exec ${CONTAINER_NAME} pytest tests/ -v --tb=short"
            }
        }

        stage('Health Check') {
            steps {
                echo '=== Checking /health endpoint ==='
                sh "curl -f http://localhost:${APP_PORT}/health || exit 1"
            }
        }

        stage('Generate Build Report') {
            steps {
                echo '=== Build Report ==='
                sh """
                    echo "==============================="
                    echo "  BUILD SUMMARY"
                    echo "==============================="
                    echo "  Job       : ${JOB_NAME}"
                    echo "  Build #   : ${BUILD_NUMBER}"
                    echo "  Image     : ${IMAGE_NAME}:${IMAGE_TAG}"
                    echo "  Status    : SUCCESS"
                    echo "  Timestamp : \$(date)"
                    echo "==============================="
                """
            }
        }
    }

    post {
        always {
            echo '=== Cleanup: Stopping test container ==='
            sh "docker rm -f ${CONTAINER_NAME} || true"
        }
        success {
            echo '✅ Pipeline PASSED — Docker image is ready.'
        }
        failure {
            echo '❌ Pipeline FAILED — Check logs above.'
            sh "docker rm -f ${CONTAINER_NAME} || true"
        }
    }
}