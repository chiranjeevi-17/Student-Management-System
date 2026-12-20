
pipeline {
    agent any

    environment {
        DOCKER_PATH = 'C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe'
        PYTHON_PATH = 'C:/Program Files/Python311/python.exe'
        IMAGE_NAME = 'student-management-system'
    }

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'GitHub checkout completed successfully.'
            }
        }

        stage('Check Python') {
            steps {
                bat '"%PYTHON_PATH%" --version'
            }
        }

        stage('Check Docker') {
            steps {
                bat '"%DOCKER_PATH%" version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON_PATH%" -m pip install -r requirements.txt'
            }
        }

        stage('Syntax Check') {
            steps {
                bat '"%PYTHON_PATH%" -m py_compile app.py'
                echo 'Python syntax check successful.'
            }
        }

        stage('Run Unit Tests') {
            steps {
                bat '"%PYTHON_PATH%" -m unittest discover -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"%DOCKER_PATH%" build -t %IMAGE_NAME%:%BUILD_NUMBER% .'
            }
        }

        stage('Verify Docker Image') {
            steps {
                bat '"%DOCKER_PATH%" image inspect %IMAGE_NAME%:%BUILD_NUMBER%'
                echo 'Docker image verified successfully.'
            }
        }
    }

    post {
        success {
            echo '========================================'
            echo 'BUILD SUCCESSFUL'
            echo 'Application checked successfully.'
            echo 'Docker image built successfully.'
            echo '========================================'
        }

        failure {
            echo '========================================'
            echo 'BUILD FAILED'
            echo 'Check the failed stage in Console Output.'
            echo '========================================'
        }

        always {
            echo 'Jenkins pipeline execution finished.'
        }
    }
}
