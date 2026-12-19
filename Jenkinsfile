pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/Firstname-lastname1054/housing.git'
            }
        }

        stage('Build Image') {
            steps {
                sh "docker build -t housing-predict:${BUILD_NUMBER} ."
            }
        }

        stage('Run Inference Container') {
            steps {
                sh "docker run --rm --name housing-predict-${BUILD_NUMBER} housing-predict:${BUILD_NUMBER}"
            }
        }
    }

    post {
        always {
            sh "docker rmi housing-predict:${BUILD_NUMBER} || true"
        }
    }
}
