pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Getting code from GitHub'
                checkout scm
            }
        }

        stage('Check Docker Access') {
            steps {
                bat '"C:/Users/Afnan shariff/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:/Users/Afnan shariff/AppData/Local/Programs/Python/Python312/python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Syntax Check') {
            steps {
                bat '"C:/Users/Afnan shariff/AppData/Local/Programs/Python/Python312/python.exe" -m compileall -q app.py tests'
            }
        }

        stage('Run Unit Tests') {
            steps {
                bat '"C:/Users/Afnan shariff/AppData/Local/Programs/Python/Python312/python.exe" -m unittest discover -s tests -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Student Management System Docker Image'
                bat '"C:/Users/Afnan shariff/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" build -t student-management-system:%BUILD_NUMBER% .'
            }
        }
    }

    post {
        success {
            echo 'BUILD SUCCESSFUL! Docker image created.'
        }
        failure {
            echo 'BUILD FAILED!'
        }
    }
}
