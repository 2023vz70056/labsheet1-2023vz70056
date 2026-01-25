pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Setup') {
            steps {
                // Ensure pip exists and install required tools for this job
                sh '''
                  set -e
                  python3 --version
                  python3 -m ensurepip --upgrade || true
                  python3 -m pip install --user --upgrade pip setuptools wheel pytest
                  # Make sure user bin is on PATH for this shell
                  export PATH="$HOME/.local/bin:$PATH"
                  pytest --version
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                  export PATH="$HOME/.local/bin:$PATH"
                  pytest
                '''
            }
        }

        stage('Package') {
            steps {
                sh '''
                  export PATH="$HOME/.local/bin:$PATH"
                  python3 setup.py bdist_wheel
                  ls -l dist/
                '''
            }
        }
    }
}
