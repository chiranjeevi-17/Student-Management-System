
pipeline {
    agent any

    environment {
        DOCKER_PATH = 'C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe'
        IMAGE_NAME = 'dheerajanchan24/student-management-system'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'GitHub checkout completed.'
            }
        }

        stage('Check Docker Access') {
            steps {
                bat '"%DOCKER_PATH%" version'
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
                bat '"%DOCKER_PATH%" build -t student-management-system:%BUILD_NUMBER% .'
            }
        }

        stage('Docker Hub Login Test') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-new',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    powershell '''
                        $ErrorActionPreference = "Stop"

                        $dockerPath = $env:DOCKER_PATH
                        $configPath = Join-Path $env:WORKSPACE "docker-auth-test"

                        New-Item -ItemType Directory -Force -Path $configPath | Out-Null

                        $env:DOCKER_CONFIG = $configPath

                        $psi = New-Object System.Diagnostics.ProcessStartInfo
                        $psi.FileName = $dockerPath
                        $psi.Arguments = "login --username `"$env:DOCKER_USER`" --password-stdin"
                        $psi.RedirectStandardInput = $true
                        $psi.RedirectStandardOutput = $true
                        $psi.RedirectStandardError = $true
                        $psi.UseShellExecute = $false
                        $psi.CreateNoWindow = $true

                        $process = [System.Diagnostics.Process]::Start($psi)

                        $process.StandardInput.WriteLine($env:DOCKER_TOKEN)
                        $process.StandardInput.Close()

                        $stdoutTask = $process.StandardOutput.ReadToEndAsync()
                        $stderrTask = $process.StandardError.ReadToEndAsync()

                        $process.WaitForExit()

                        $output = $stdoutTask.Result
                        $errorOutput = $stderrTask.Result

                        if ($output) {
                            Write-Host $output
                        }

                        if ($errorOutput) {
                            Write-Host $errorOutput
                        }

                        if ($process.ExitCode -ne 0) {
                            throw "Docker Hub login failed with exit code $($process.ExitCode)"
                        }

                        Write-Host "Docker Hub login test succeeded."
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline and Docker Hub login test completed successfully.'
        }

        failure {
            echo 'Pipeline failed. Check the Console Output.'
        }
    }
}
