
pipeline {

    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout Code') {
            steps {
                echo 'Checking out code from GitHub'
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Install Playwright Browser') {
            steps {
                sh '''
                    .venv/bin/python -m playwright install --with-deps chromium
                '''
            }
        }

        stage('Run Pytest Automation') {
            steps {
                sh '''
                    mkdir -p reports
                    .venv/bin/python -m pytest
                '''
            }
        }
    }

    post {

        always {

            echo 'Publishing test results'

            junit(
                testResults: 'reports/junit.xml',
                allowEmptyResults: true
            )

            archiveArtifacts(
                artifacts: 'reports/*.html',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'Automation execution completed successfully!'
        }

        failure {
            echo 'Automation execution failed. Check the console output.'
        }
    }
}
