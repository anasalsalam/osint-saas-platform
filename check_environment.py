#!/usr/bin/env python3
"""
Environment and Requirements Verification Script
ملف التحقق من البيئة والمتطلبات
"""

import os
import sys
import subprocess
from typing import Tuple, List
from pathlib import Path


class EnvironmentChecker:
    """Check system requirements and dependencies"""
    
    def __init__(self):
        self.checks = {'passed': 0, 'failed': 0}
        
    def print_header(self, title: str) -> None:
        """Print formatted header"""
        print("\n" + "=" * 70)
        print(f"  {title}")
        print("=" * 70 + "\n")
    
    def check_command(self, cmd: str, name: str) -> bool:
        """Check if command exists"""
        try:
            result = subprocess.run(
                f"{cmd} --version",
                shell=True,
                capture_output=True,
                timeout=5
            )
            exists = result.returncode == 0
            symbol = "✅" if exists else "❌"
            print(f"{symbol} {name}")
            if exists:
                self.checks['passed'] += 1
            else:
                self.checks['failed'] += 1
            return exists
        except Exception as e:
            print(f"❌ {name} - Error: {str(e)}")
            self.checks['failed'] += 1
            return False
    
    def check_python_version(self) -> bool:
        """Check Python version (3.11+)"""
        version_info = sys.version_info
        is_compatible = version_info.major == 3 and version_info.minor >= 11
        symbol = "✅" if is_compatible else "❌"
        print(f"{symbol} Python {version_info.major}.{version_info.minor}.{version_info.micro}")
        if is_compatible:
            self.checks['passed'] += 1
        else:
            self.checks['failed'] += 1
        return is_compatible
    
    def check_ports(self) -> None:
        """Check if required ports are available"""
        ports = {
            3000: "Frontend",
            5432: "PostgreSQL",
            6379: "Redis",
            8000: "Django",
        }
        
        for port, service in ports.items():
            try:
                import socket
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                result = sock.connect_ex(('127.0.0.1', port))
                sock.close()
                
                if result == 0:
                    print(f"⚠️  Port {port} ({service}) - IN USE")
                    print(f"   Change port in docker-compose.yml if needed")
                else:
                    print(f"✅ Port {port} ({service}) - Available")
                    self.checks['passed'] += 1
            except Exception as e:
                print(f"❓ Port {port} ({service}) - Check failed: {str(e)}")
    
    def check_files(self) -> None:
        """Check if required files exist"""
        files = {
            'backend/requirements.txt': 'Backend requirements',
            'backend/manage.py': 'Django manage script',
            'backend/.env': 'Backend environment',
            'docker-compose.yml': 'Docker configuration',
            'frontend/package.json': 'Frontend package',
            'README.md': 'Documentation',
        }
        
        for file_path, name in files.items():
            full_path = Path(file_path)
            exists = full_path.exists()
            symbol = "✅" if exists else "❌"
            print(f"{symbol} {name} ({file_path})")
            if exists:
                self.checks['passed'] += 1
            else:
                self.checks['failed'] += 1
    
    def check_django_setup(self) -> None:
        """Check Django setup"""
        backend_path = Path('backend')
        
        checks = {
            'config/settings.py': 'Settings',
            'config/urls.py': 'URLs',
            'config/wsgi.py': 'WSGI',
            'config/asgi.py': 'ASGI',
            'apps/scans/models.py': 'Models',
            'apps/scans/views.py': 'Views',
            'apps/scans/admin.py': 'Admin',
        }
        
        for file_path, name in checks.items():
            full_path = backend_path / file_path
            exists = full_path.exists()
            symbol = "✅" if exists else "❌"
            print(f"{symbol} Django {name} ({file_path})")
            if exists:
                self.checks['passed'] += 1
            else:
                self.checks['failed'] += 1
    
    def check_frontend_setup(self) -> None:
        """Check React setup"""
        frontend_path = Path('frontend')
        
        checks = {
            'src/App.jsx': 'React App',
            'src/App.css': 'Styles',
            'Dockerfile': 'Docker',
        }
        
        for file_path, name in checks.items():
            full_path = frontend_path / file_path
            exists = full_path.exists()
            symbol = "✅" if exists else "❌"
            print(f"{symbol} Frontend {name} ({file_path})")
            if exists:
                self.checks['passed'] += 1
            else:
                self.checks['failed'] += 1
    
    def run_all_checks(self) -> bool:
        """Run all environment checks"""
        print("\n╔" + "=" * 68 + "╗")
        print("║" + "  🔍 OSINT Platform - Environment Checker".ljust(68) + "║")
        print("╚" + "=" * 68 + "╝\n")
        
        # System checks
        self.print_header("🖥️  SYSTEM REQUIREMENTS")
        self.check_python_version()
        self.check_command('python3', 'Python 3')
        self.check_command('pip', 'Pip')
        self.check_command('docker', 'Docker')
        self.check_command('docker-compose', 'Docker Compose')
        self.check_command('node', 'Node.js')
        self.check_command('npm', 'NPM')
        self.check_command('git', 'Git')
        
        # Port checks
        self.print_header("🔌 PORT AVAILABILITY")
        self.check_ports()
        
        # File checks
        self.print_header("📁 PROJECT FILES")
        self.check_files()
        
        # Django checks
        self.print_header("🎯 DJANGO CONFIGURATION")
        self.check_django_setup()
        
        # Frontend checks
        self.print_header("⚛️  REACT CONFIGURATION")
        self.check_frontend_setup()
        
        # Summary
        self.print_summary()
        
        return self.checks['failed'] == 0
    
    def print_summary(self) -> None:
        """Print summary of checks"""
        total = self.checks['passed'] + self.checks['failed']
        
        self.print_header("📊 SUMMARY")
        print(f"Total Checks:    {total}")
        print(f"Passed:          {self.checks['passed']} ✅")
        print(f"Failed:          {self.checks['failed']} ❌")
        print()
        
        if self.checks['failed'] == 0:
            print("✅ All checks passed! Your environment is ready.")
            print("   Next steps:")
            print("   1. docker-compose up -d")
            print("   2. docker-compose exec backend python manage.py migrate")
            print("   3. docker-compose exec backend python manage.py createsuperuser")
        else:
            print(f"⚠️  {self.checks['failed']} check(s) failed.")
            print("   Please install missing requirements.")
        
        print("\n" + "=" * 70 + "\n")


def main():
    """Main entry point"""
    checker = EnvironmentChecker()
    success = checker.run_all_checks()
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
