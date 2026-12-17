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

