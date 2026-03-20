"""
Comprehensive Test Suite for OSINT SaaS Platform
اختبار شامل لمنصة OSINT SaaS
"""

import os
import sys
import subprocess
import json
from pathlib import Path
from typing import Dict, List, Tuple


class TestRunner:
    """Main test runner class"""
    
    def __init__(self):
        self.results = {
            'passed': [],
            'failed': [],
            'warnings': [],
            'total': 0
        }
        self.base_path = Path(__file__).parent
        
    def print_header(self, title: str) -> None:
        """Print formatted header"""
        print("\n" + "=" * 70)
        print(f"  {title}")
        print("=" * 70 + "\n")
    
    def test_result(self, name: str, passed: bool, message: str = "") -> None:
        """Record test result"""
        self.results['total'] += 1
        if passed:
            self.results['passed'].append(name)
            print(f"✅ {name}")
        else:
            self.results['failed'].append(name)
            print(f"❌ {name}")
        if message:
            print(f"   {message}")
    
    def test_file_exists(self, path: str, name: str) -> None:
        """Test if file exists"""
        exists = os.path.exists(path)
        self.test_result(f"File exists: {name}", exists, f"Path: {path}")
        return exists
    
    def test_file_content(self, path: str, required_strings: List[str], name: str) -> None:
        """Test if file contains required content"""
        if not os.path.exists(path):
            self.test_result(f"File content: {name}", False, "File not found")
            return
        
        try:
            with open(path, 'r') as f:
                content = f.read()
            all_found = all(s in content for s in required_strings)
            self.test_result(f"File content: {name}", all_found, f"Path: {path}")
        except Exception as e:
            self.test_result(f"File content: {name}", False, str(e))
    
    def run_command(self, cmd: str, name: str, cwd: str = None) -> Tuple[bool, str]:
        """Run shell command and capture output"""
        try:
            result = subprocess.run(
                cmd,
                shell=True,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=30
            )
            success = result.returncode == 0
            output = result.stdout + result.stderr
            self.test_result(name, success, output[:200] if not success else "")
            return success, output
        except subprocess.TimeoutExpired:
            self.test_result(name, False, "Command timeout")
            return False, ""
        except Exception as e:
            self.test_result(name, False, str(e))
            return False, ""
    
    # ==================== BACKEND TESTS ====================
    
    def test_backend_structure(self) -> None:
        """Test backend directory structure"""
        self.print_header("🔧 BACKEND STRUCTURE TESTS")
        
        files = {
            'backend/requirements.txt': 'Django',
            'backend/manage.py': 'DJANGO_SETTINGS_MODULE',
            'backend/.env': 'SECRET_KEY',
            'backend/config/settings.py': 'INSTALLED_APPS',
            'backend/config/urls.py': 'urlpatterns',
            'backend/config/wsgi.py': 'application',
            'backend/config/asgi.py': 'application',
            'backend/apps/scans/models.py': 'class Scan',
            'backend/apps/scans/views.py': 'class ScanViewSet',
            'backend/apps/scans/serializers.py': 'class ScanDetailSerializer',
            'backend/apps/scans/tasks.py': 'def run_whois_scan',
            'backend/apps/scans/admin.py': '@admin.register',
            'backend/apps/scans/apps.py': 'class ScansConfig',
            'backend/Dockerfile': 'FROM python',
        }
        
        for file_path, required_content in files.items():
            full_path = self.base_path / file_path
            self.test_file_content(str(full_path), [required_content], file_path)
    
    def test_backend_dependencies(self) -> None:
        """Test if all required packages are available"""
        self.print_header("📦 BACKEND DEPENDENCIES TESTS")
        
        required_packages = [
            'Django==4.2',
            'djangorestframework==3.14',
            'django-cors-headers==4.3',
            'celery==5.3',
            'channels==4.0',
            'redis==5.0',
            'python-whois==0.9',
            'requests==2.31',
            'psycopg2-binary==2.9',
            'gunicorn==21.2',
        ]
        
        requirements_file = self.base_path / 'backend/requirements.txt'
        
        try:
            with open(requirements_file, 'r') as f:
                content = f.read()
            
            for package in required_packages:
                package_name = package.split('==')[0]
                found = package_name in content or package in content
                self.test_result(f"Package: {package_name}", found)
        except Exception as e:
            self.test_result("Read requirements.txt", False, str(e))
    
    def test_django_configuration(self) -> None:
        """Test Django configuration"""
        self.print_header("⚙️ DJANGO CONFIGURATION TESTS")
        
        settings_file = self.base_path / 'backend/config/settings.py'
        
        required_settings = [
            'SECRET_KEY',
            'INSTALLED_APPS',
            'MIDDLEWARE',
            'DATABASES',
            'REST_FRAMEWORK',
            'CORS_ALLOWED_ORIGINS',
            'CHANNEL_LAYERS',
            'CELERY_BROKER_URL',
            'SECURE_SSL_REDIRECT',
        ]
        
        try:
            with open(settings_file, 'r') as f:
                content = f.read()
            
            for setting in required_settings:
                found = setting in content
                self.test_result(f"Setting: {setting}", found)
        except Exception as e:
            self.test_result("Read settings.py", False, str(e))
    
    def test_models(self) -> None:
        """Test Django models"""
        self.print_header("🗄️ DATABASE MODELS TESTS")
        
        models_file = self.base_path / 'backend/apps/scans/models.py'
        
        required_models = [
            'class Scan',
            'class ScanResult',
            'class PortScanResult',
            'class SubdomainResult',
            'class SSLCertificateResult',
            'class WHOISResult',
            'class IPGeolocationResult',
        ]
        
        try:
            with open(models_file, 'r') as f:
                content = f.read()
            
            for model in required_models:
                found = model in content
                self.test_result(f"Model: {model}", found)
        except Exception as e:
            self.test_result("Read models.py", False, str(e))
    
    # ==================== FRONTEND TESTS ====================
    
    def test_frontend_structure(self) -> None:
        """Test frontend directory structure"""
        self.print_header("🎨 FRONTEND STRUCTURE TESTS")
        
        files = {
            'frontend/package.json': 'react',
            'frontend/Dockerfile': 'FROM node',
            'frontend/src/App.jsx': 'function App',
            'frontend/src/App.css': '.app',
        }
        
        for file_path, required_content in files.items():
            full_path = self.base_path / file_path
            self.test_file_content(str(full_path), [required_content], file_path)
    
    def test_frontend_dependencies(self) -> None:
        """Test frontend dependencies"""
        self.print_header("📦 FRONTEND DEPENDENCIES TESTS")
        
        package_file = self.base_path / 'frontend/package.json'
        
        try:
            with open(package_file, 'r') as f:
                package_data = json.load(f)
            
            required_deps = {
                'dependencies': ['react', 'axios', 'react-router-dom'],
                'scripts': ['dev', 'build', 'start'],
            }
            
            for section, items in required_deps.items():
                if section == 'dependencies':
                    deps = list(package_data.get('dependencies', {}).keys())
                    for item in items:
                        found = any(item in dep for dep in deps)
                        self.test_result(f"Dependency: {item}", found)
                elif section == 'scripts':
                    scripts = list(package_data.get('scripts', {}).keys())
                    for item in items:
                        found = item in scripts
                        self.test_result(f"Script: {item}", found)
        except Exception as e:
            self.test_result("Parse package.json", False, str(e))
    
    # ==================== DOCKER TESTS ====================
    
    def test_docker_configuration(self) -> None:
        """Test Docker configuration"""
        self.print_header("🐳 DOCKER CONFIGURATION TESTS")
        
        docker_file = self.base_path / 'docker-compose.yml'
        
        required_services = [
            'services:',
            'db:',
            'redis:',
            'backend:',
            'frontend:',
        ]
        
        try:
            with open(docker_file, 'r') as f:
                content = f.read()
            
            for service in required_services:
                found = service in content
                self.test_result(f"Service: {service}", found)
        except Exception as e:
            self.test_result("Read docker-compose.yml", False, str(e))
    
    # ==================== CONFIGURATION TESTS ====================
    
    def test_environment_files(self) -> None:
        """Test environment files"""
        self.print_header("🔐 ENVIRONMENT CONFIGURATION TESTS")
        
        env_file = self.base_path / 'backend/.env'
        gitignore_file = self.base_path / '.gitignore'
        
        # Test .env
        self.test_file_exists(str(env_file), '.env file')
        
        # Test .gitignore
        self.test_file_exists(str(gitignore_file), '.gitignore file')
        
        gitignore_patterns = [
            '__pycache__',
            '*.pyc',
            '.venv',
            'node_modules',
            '.env',
            '*.log',
        ]
        
        try:
            with open(gitignore_file, 'r') as f:
                gitignore_content = f.read()
            
            for pattern in gitignore_patterns:
                found = pattern in gitignore_content
                self.test_result(f"Gitignore pattern: {pattern}", found)
        except Exception as e:
            self.test_result("Read .gitignore", False, str(e))
    
    # ==================== DOCUMENTATION TESTS ====================
    
    def test_documentation(self) -> None:
        """Test documentation files"""
        self.print_header("📚 DOCUMENTATION TESTS")
        
        docs = {
            'README.md': ['# OSINT', 'Quick Start', 'Installation'],
            '.gitignore': ['__pycache__', 'node_modules'],
        }
        
        for doc_file, required_content in docs.items():
            full_path = self.base_path / doc_file
            self.test_file_content(str(full_path), required_content, doc_file)
    
    # ==================== SECURITY TESTS ====================
    
    def test_security_configuration(self) -> None:
        """Test security configuration"""
        self.print_header("🔒 SECURITY CONFIGURATION TESTS")
        
        settings_file = self.base_path / 'backend/config/settings.py'
        
        security_settings = [
            'SECURE_SSL_REDIRECT',
            'SESSION_COOKIE_SECURE',
            'CSRF_COOKIE_SECURE',
            'SECURE_CONTENT_SECURITY_POLICY',
            'REST_FRAMEWORK',  # For throttling
        ]
        
        try:
            with open(settings_file, 'r') as f:
                content = f.read()
            
            for setting in security_settings:
                found = setting in content
                self.test_result(f"Security setting: {setting}", found)
        except Exception as e:
            self.test_result("Check security settings", False, str(e))
    
    # ==================== MAIN RUNNER ====================
    
    def run_all_tests(self) -> None:
        """Run all tests"""
        print("\n")
        print("╔" + "=" * 68 + "╗")
        print("║" + " " * 68 + "║")
        print("║" + "  🛡️  OSINT SaaS Platform - Comprehensive Test Suite  🛡️".center(68) + "║")
        print("║" + " " * 68 + "║")
        print("╚" + "=" * 68 + "╝")
        
        # Run all test groups
        self.test_backend_structure()
        self.test_backend_dependencies()
        self.test_django_configuration()
        self.test_models()
        self.test_frontend_structure()
        self.test_frontend_dependencies()
        self.test_docker_configuration()
        self.test_environment_files()
        self.test_documentation()
        self.test_security_configuration()
        
        # Print summary
        self.print_summary()
    
    def print_summary(self) -> None:
        """Print test summary"""
        self.print_header("📊 TEST SUMMARY")
        
        total = self.results['total']
        passed = len(self.results['passed'])
        failed = len(self.results['failed'])
        success_rate = (passed / total * 100) if total > 0 else 0
        
        print(f"Total Tests:     {total}")
        print(f"Passed:          {passed} ✅")
        print(f"Failed:          {failed} ❌")
        print(f"Success Rate:    {success_rate:.1f}%")
        print()
        
        if failed > 0:
            print("Failed Tests:")
            for test in self.results['failed']:
                print(f"  ❌ {test}")
        
        print("\n" + "=" * 70)
        
        if failed == 0:
            print("✅ ALL TESTS PASSED! Your project is ready to run! 🚀")
        else:
            print(f"⚠️  {failed} test(s) failed. Please fix them before deployment.")
        
        print("=" * 70 + "\n")
        
        return failed == 0


def main():
    """Main entry point"""
    runner = TestRunner()
    success = runner.run_all_tests()
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
