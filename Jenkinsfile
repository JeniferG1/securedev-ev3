pipeline {
    agent any
    environment {
        APP_NAME = "securedev-app"
        APP_PORT = "5001"
    }
    stages {
        stage('1. Construccion') {
            steps {
                echo 'Construyendo imagen Docker...'
                sh 'docker build -t ${APP_NAME}:latest .'
            }
        }
        stage('2. Despliegue Staging') {
            steps {
                echo 'Levantando contenedor temporal...'
                sh 'docker rm -f ${APP_NAME}-test || true'
                sh 'docker run -d --name ${APP_NAME}-test --network devsecops-net -p ${APP_PORT}:5000 ${APP_NAME}:latest'
                sh 'sleep 8'
            }
        }
        stage('3. Pruebas de Seguridad OWASP ZAP') {
            steps {
                echo 'Ejecutando escaneo con OWASP ZAP...'
                sh 'chmod 777 .'
                sh '''
                docker run --rm --network devsecops-net \
                  -v $(pwd):/zap/wrk/:rw \
                  ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
                  -t http://${APP_NAME}-test:5000 \
                  -r reporte_zap.html || true
                '''
            }
        }
        stage('4. Despliegue Produccion') {
            steps {
                echo 'Desplegando en produccion...'
                sh 'docker rm -f ${APP_NAME}-prod || true'
                sh 'docker run -d --name ${APP_NAME}-prod --network devsecops-net -p 8085:5000 ${APP_NAME}:latest'
            }
        }
    }
}