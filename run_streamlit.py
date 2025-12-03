#!/usr/bin/env python3
"""
Streamlit Dashboard Launcher for Health Dimensions Module

This script helps users easily launch the Streamlit dashboard for the
Health and Its Dimensions educational module.

Usage:
    python run_streamlit.py

Or simply:
    python -m streamlit run streamlit_app.py

Created by: Dr Siddalingaiah H S
"""

import subprocess
import sys
from pathlib import Path


def check_requirements():
    """Check if required packages are installed"""
    required_packages = ['streamlit', 'pandas', 'numpy', 'plotly']
    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Installing missing packages...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
            print("✅ Packages installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please run: pip install -r requirements.txt")
            return False

    return True

def main():
    """Main launcher function"""
    print("🩺 Health Dimensions Module - Streamlit Dashboard")
    print("=" * 55)
    print("Created by: Dr Siddalingaiah H S")
    print("Professor, Community Medicine, SIMSRH, Tumkur")
    print()

    # Check if streamlit_app.py exists
    if not Path('streamlit_app.py').exists():
        print("❌ Error: streamlit_app.py not found in current directory")
        print("   Please make sure you're running this from the module root directory")
        sys.exit(1)

    # Check requirements
    if not check_requirements():
        sys.exit(1)

    print("🚀 Starting Streamlit dashboard...")
    print("📱 The dashboard will open in your default web browser")
    print("🔗 If it doesn't open automatically, visit: http://localhost:8501")
    print()
    print("💡 Tips:")
    print("   - Use the sidebar to navigate between different sections")
    print("   - Complete the health assessment to see your personal profile")
    print("   - Try the interactive quiz to test your knowledge")
    print("   - Press Ctrl+C in this terminal to stop the server")
    print()
    print("-" * 55)

    try:
        # Launch Streamlit
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run',
            'streamlit_app.py',
            '--server.headless', 'true',
            '--server.port', '8501'
        ])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped. Thank you for using the Health Dimensions Module!")
    except Exception as e:
        print(f"\n❌ Error starting dashboard: {e}")
        print("💡 Make sure you have Python installed and try: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
