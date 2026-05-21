#!/usr/bin/env python3
"""
Setup script for Retail Analysis Project
Installs dependencies and verifies environment
"""

import subprocess
import sys
import os


def check_python_version():
    """Verify Python version is 3.8+"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        return False
    print(f"✓ Python {sys.version.split()[0]} detected")
    return True


def install_requirements():
    """Install required packages from requirements.txt"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt', '-q'])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False


def create_output_directory():
    """Create output directory for results"""
    os.makedirs('output', exist_ok=True)
    print("✓ Output directory ready")


def verify_data_file():
    """Check if data file exists"""
    if os.path.exists('data/store_sales.csv'):
        import pandas as pd
        try:
            df = pd.read_csv('data/store_sales.csv', nrows=1)
            print(f"✓ Data file found and readable")
            return True
        except Exception as e:
            print(f"❌ Error reading data file: {e}")
            return False
    else:
        print("❌ Data file not found: data/store_sales.csv")
        return False


def test_imports():
    """Test that all required packages can be imported"""
    print("\n🔍 Verifying imports...")
    try:
        import pandas
        import seaborn
        import matplotlib
        print("✓ All required packages available")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        return False


def main():
    """Run complete setup"""
    print("=" * 60)
    print("RETAIL ANALYSIS PROJECT - SETUP")
    print("=" * 60)
    
    checks = [
        ("Python version", check_python_version),
        ("Requirements installation", install_requirements),
        ("Output directory", create_output_directory),
        ("Data file", verify_data_file),
        ("Package imports", test_imports),
    ]
    
    all_passed = True
    for name, check_func in checks:
        try:
            if not check_func():
                all_passed = False
        except Exception as e:
            print(f"❌ {name} check failed: {e}")
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ SETUP COMPLETE - Ready to run analysis!")
        print("\nQuick start commands:")
        print("  python main_analysis.py       # Run full analysis")
        print("  python quick_analysis.py      # Run fast analysis (<5s)")
        print("  jupyter notebook analysis.ipynb  # Open interactive notebook")
        print("=" * 60)
        return 0
    else:
        print("❌ SETUP FAILED - Please fix errors above")
        print("=" * 60)
        return 1


if __name__ == '__main__':
    sys.exit(main())
