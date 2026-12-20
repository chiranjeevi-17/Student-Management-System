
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

        stage('Docker Credential Diagnostic') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-new',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    powershell '''
                        Write-Host "Username: $env:DOCKER_USER"
                        Write-Host "Username length: $($env:DOCKER_USER.Length)"
                        Write-Host "Token present: $([bool]$env:DOCKER_TOKEN)"
                        Write-Host "Token length: $($env:DOCKER_TOKEN.Length)"
                        Write-Host "Token has leading/trailing whitespace: $($env:DOCKER_TOKEN -ne $env:DOCKER_TOKEN.Trim())"
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'BUILD SUCCESSFUL! Credential diagnostic completed.'
        }
        failure {
            echo 'BUILD FAILED!'
        }
    }
}
