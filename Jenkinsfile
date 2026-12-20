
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
                bat '"C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:/Program Files/Python311/python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Syntax Check') {
            steps {
                bat '"C:/Program Files/Python311/python.exe" -m compileall -q app.py tests'
            }
        }

        stage('Run Unit Tests') {
            steps {
                bat '"C:/Program Files/Python311/python.exe" -m unittest discover -s tests -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Student Management System Docker Image'
                bat '"C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" build -t student-management-system:%BUILD_NUMBER% .'
            }
        }

        stage('Docker Hub Login') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-new',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    bat '''
                        @echo off
                        if "%DOCKER_USER%"=="dheerajanchan24" (
                            echo Username binding: OK
                        ) else (
                            echo Username binding: WRONG
                        )

                        if defined DOCKER_TOKEN (
                            echo Password binding: PRESENT
                        ) else (
                            echo Password binding: MISSING
                        )
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'BUILD SUCCESSFUL! Credential binding test passed.'
        }
        failure {
            echo 'BUILD FAILED!'
        }
    }
}
