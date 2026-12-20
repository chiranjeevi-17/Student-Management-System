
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
                bat '"C:/Program Files/Python311/python.exe" -m py_compile app.py'
            }
        }

        stage('Run Unit Tests') {
            steps {
                bat '"C:/Program Files/Python311/python.exe" -m unittest discover -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" build -t student-management-system:%BUILD_NUMBER% .'
            }
        }

        stage('Docker Token Fingerprint') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-new',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    powershell '''
                        $bytes = [System.Text.Encoding]::UTF8.GetBytes($env:DOCKER_TOKEN)
                        $sha = [System.Security.Cryptography.SHA256]::Create()
                        $hash = [BitConverter]::ToString($sha.ComputeHash($bytes)).Replace("-", "")

                        Write-Host "Jenkins username: $env:DOCKER_USER"
                        Write-Host "Jenkins fingerprint: $hash"

                        $sha.Dispose()
                    '''
                }
            }
        }

        stage('Push Instructions') {
            steps {
                echo 'Fingerprint diagnostic completed. Docker login and push are temporarily disabled.'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully. Check the Jenkins fingerprint against the local fingerprint.'
        }

        failure {
            echo 'Pipeline failed. Check the Console Output for the failing stage.'
        }
    }
}
