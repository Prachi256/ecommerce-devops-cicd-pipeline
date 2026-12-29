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

    }
}
