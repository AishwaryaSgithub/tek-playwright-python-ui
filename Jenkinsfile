
pipeline {
    agent any

    triggers {
        // Check GitHub for code changes every hour
        //pollSCM('H H 1 * *')
        pollSCM('H * * * *')

        // Execute tests every Sunday
        //cron('H H * * 0')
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
                    python -m venv venv
                    venv\\Scripts\\python.exe -m pip install -r requirements.txt
                '''
            }
        }

        stage('Install Browser') {
            steps {
                bat '''
                    venv\\Scripts\\playwright.exe install chromium
                '''
            }
        }

        stage('Run Tests') {
            steps {
                bat '''
                    if not exist reports mkdir reports
                    venv\\Scripts\\python.exe -m pytest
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
    }
}
