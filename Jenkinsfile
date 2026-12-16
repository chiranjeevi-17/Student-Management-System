pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                echo 'Getting code from GitHub'
                checkout scm
            }
        }
        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }
        stage('Syntax Check') {
            steps {
                bat 'python -m compileall -q app.py tests'
            }
        }
        stage('Run Unit Tests') {
            steps {
                bat 'python -m unittest discover -s tests -v'
            }
        }
    }
    post {
        success {
            echo 'BUILD SUCCESSFUL!'
        }
        failure {
            echo 'BUILD FAILED!'
        }
    }
}
