pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/lamasbah/Viva-2-Devops.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv venv'
                sh 'venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Run Flask Unit Tests') {
            steps {
                sh 'venv/bin/python -m unittest discover -s tests -v'
            }
        }
    }

    post {
        success {
            echo 'All Flask application tests passed!'
        }
        failure {
            echo 'Flask application tests failed.'
        }
    }
}
