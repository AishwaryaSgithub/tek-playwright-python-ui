
pipeline {
    agent any

    triggers {
        pollSCM('H * * * *')
    }

    stages {

        stage('Checkout Code') {
            steps {
                echo 'Checking out source code'
                checkout scm
            }
        }

        stage('Verify Python') {
            steps {
                bat '''
                    echo Checking Python installation
                    where python
                    python --version
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Setup Python Environment') {
            steps {
                bat '''
                    echo Creating Python virtual environment

                    if exist venv rmdir /s /q venv

                    python -m venv venv
                    if errorlevel 1 exit /b 1

                    echo Upgrading pip

                    venv\\Scripts\\python.exe -m pip install --upgrade pip
                    if errorlevel 1 exit /b 1

                    echo Installing project dependencies

                    venv\\Scripts\\python.exe -m pip install --no-cache-dir -r requirements.txt
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Verify Dependencies') {
            steps {
                bat '''
                    echo Verifying Python packages

                    venv\\Scripts\\python.exe --version

                    venv\\Scripts\\python.exe -c "import pytest, playwright, greenlet; print('All dependencies imported successfully')"
                    if errorlevel 1 exit /b 1

                    venv\\Scripts\\python.exe -m pip check
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Install Playwright Browser') {
            steps {
                bat '''
                    echo Installing Chromium browser

                    venv\\Scripts\\python.exe -m playwright install chromium
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Run Pytest Automation') {
            steps {
                bat '''
                    echo Executing SauceDemo automation tests

                    if not exist reports mkdir reports

                    venv\\Scripts\\python.exe -m pytest
                    if errorlevel 1 exit /b 1
                '''
            }
        }
    }

    post {
        always {
            echo 'Publishing test results'

            junit testResults: 'reports/junit.xml',
                  allowEmptyResults: true

            archiveArtifacts artifacts: 'reports/*.html',
                             allowEmptyArchive: true
        }

        success {
            echo 'SauceDemo automation completed successfully!'
        }

        failure {
            echo 'Automation execution failed. Check console output.'
        }
    }
}
