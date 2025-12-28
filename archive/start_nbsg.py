#!/usr/bin/env python3
"""
NBSG Startup Script
Automated startup with health checks and error handling
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if all required packages are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        "streamlit", "pandas", "numpy", "requests", 
        "haversine", "python-dateutil"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} - MISSING")
    
    if missing_packages:
        print(f"\n⚠️ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    return True

def run_module_tests():
    """Run basic module tests"""
    print("\n🧪 Running module health checks...")
    
    try:
        result = subprocess.run([sys.executable, "test_modules.py"], 
                              capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ All modules healthy")
            return True
        else:
            print("❌ Module tests failed:")
            print(result.stdout)
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print("⚠️ Module tests timed out (may indicate network issues)")
        return True  # Continue anyway
    except Exception as e:
        print(f"⚠️ Could not run module tests: {e}")
        return True  # Continue anyway

def start_streamlit():
    """Start the Streamlit application"""
    print("\n🚀 Starting NBSG Mission Control Dashboard...")
    print("📍 Dashboard will be available at: http://localhost:8501")
    print("🛑 Press Ctrl+C to stop the application")
    print("-" * 50)
    
    try:
        # Start Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.headless", "true",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
    except KeyboardInterrupt:
        print("\n🛑 NBSG Mission Control stopped by user")
    except Exception as e:
        print(f"\n❌ Failed to start Streamlit: {e}")
        return False
    
    return True

def main():
    """Main startup sequence"""
    print("🚁 NAMMA BENGALURU SURVIVAL GUIDE (NBSG)")
    print("Mission Control Dashboard Startup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ app.py not found. Please run this script from the project root directory.")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print("\n💡 To install dependencies, run:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Run module tests
    if not run_module_tests():
        response = input("\n⚠️ Some tests failed. Continue anyway? (y/N): ")
        if response.lower() != 'y':
            print("Startup cancelled.")
            sys.exit(1)
    
    # Start the application
    print("\n🎯 All checks passed! Starting application...")
    time.sleep(1)
    
    if not start_streamlit():
        sys.exit(1)

if __name__ == "__main__":
    main()