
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
                    powershell '''
                        $dockerPath = "C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe"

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

                        $output = $process.StandardOutput.ReadToEnd()
                        $errorOutput = $process.StandardError.ReadToEnd()

                        $process.WaitForExit()

                        if ($output) {
                            Write-Host $output
                        }

                        if ($errorOutput) {
                            Write-Host $errorOutput
                        }

                        if ($process.ExitCode -ne 0) {
                            exit $process.ExitCode
                        }
                    '''
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                bat '"C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" tag student-management-system:%BUILD_NUMBER% dheerajanchan24/student-management-system:%BUILD_NUMBER%'

                bat '"C:/Users/dheer/AppData/Local/Programs/DockerDesktop/resources/bin/docker.exe" push dheerajanchan24/student-management-system:%BUILD_NUMBER%'
            }
        }
    }

    post {
        success {
            echo 'SUCCESS! Student Management System image pushed to Docker Hub.'
        }

        failure {
            echo 'BUILD FAILED! Check Console Output.'
        }
    }
}
