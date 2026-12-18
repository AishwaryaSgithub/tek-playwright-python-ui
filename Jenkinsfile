
pipeline {
    agent any

    triggers {
        pollSCM('H * * * *')
    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                bat '''
                    echo Checking Python 3.12
                    py -3.12 --version
                    if errorlevel 1 exit /b 1

                    echo Creating virtual environment
                    if exist venv rmdir /s /q venv

                    py -3.12 -m venv venv
                    if errorlevel 1 exit /b 1

                    echo Upgrading pip
                    venv\\Scripts\\python.exe -m pip install --upgrade pip

                    echo Installing requirements
                    venv\\Scripts\\python.exe -m pip install --no-cache-dir -r requirements.txt
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Verify Dependencies') {
            steps {
                bat '''
                    echo Checking Python version
                    venv\\Scripts\\python.exe --version

                    echo Checking greenlet
                    venv\\Scripts\\python.exe -c "import greenlet; print('Greenlet:', greenlet.__version__)"
                    if errorlevel 1 exit /b 1

                    echo Checking Playwright
                    venv\\Scripts\\python.exe -c "from playwright.sync_api import sync_playwright; print('Playwright import successful')"
                    if errorlevel 1 exit /b 1

                    echo Checking dependencies
                    venv\\Scripts\\python.exe -m pip check
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Install Browser') {
            steps {
                bat '''
                    venv\\Scripts\\python.exe -m playwright install chromium
                    if errorlevel 1 exit /b 1
                '''
            }
        }

        stage('Run Tests') {
            steps {
                bat '''
                    if not exist reports mkdir reports

                    venv\\Scripts\\python.exe -m pytest
                    if errorlevel 1 exit /b 1
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/junit.xml',
                  allowEmptyResults: true

            archiveArtifacts artifacts: 'reports/*.html',
                             allowEmptyArchive: true
        }

        success {
            echo 'SauceDemo automation completed successfully!'
        }

        failure {
            echo 'Automation failed. Check console output.'
        }
    }
}
