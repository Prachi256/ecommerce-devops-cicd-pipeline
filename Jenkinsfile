pipeline {
    agent any

    stages {

        stage('Hello ShopEase') {
            steps {
                echo 'ShopEase pipeline has started successfully!'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/python -m pip install --upgrade pip'
                sh '.venv/bin/pip install -r backend/requirements.txt'
            }
        }

        stage('Run Python Tests') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }
        stage('Build Docker Images') {
            steps {
                sh 'docker build -t shopease-backend:${BUILD_NUMBER} -t shopease-backend:latest ./backend'
                sh 'docker build -t shopease-frontend:${BUILD_NUMBER} -t shopease-frontend:latest ./frontend'
            }
        }
	 stage('Push Images to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USER',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    sh '''
                        set +x
                        set -e

                        echo "$DOCKERHUB_TOKEN" | docker login \
                            --username "$DOCKERHUB_USER" \
                            --password-stdin

                        trap 'docker logout >/dev/null 2>&1 || true' EXIT

                        docker tag shopease-backend:${BUILD_NUMBER} \
                            "$DOCKERHUB_USER/shopease-backend:${BUILD_NUMBER}"

                        docker tag shopease-backend:latest \
                            "$DOCKERHUB_USER/shopease-backend:latest"

                        docker tag shopease-frontend:${BUILD_NUMBER} \
                            "$DOCKERHUB_USER/shopease-frontend:${BUILD_NUMBER}"

                        docker tag shopease-frontend:latest \
                            "$DOCKERHUB_USER/shopease-frontend:latest"

                        docker push "$DOCKERHUB_USER/shopease-backend:${BUILD_NUMBER}"
                        docker push "$DOCKERHUB_USER/shopease-backend:latest"

                        docker push "$DOCKERHUB_USER/shopease-frontend:${BUILD_NUMBER}"
                        docker push "$DOCKERHUB_USER/shopease-frontend:latest"
                    '''
                }
            }
        }
    }
}
