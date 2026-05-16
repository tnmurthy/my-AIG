#!/usr/bin/env python3
"""
AIGen Quick Start
One-command setup and demo
"""

import subprocess
import sys
from pathlib import Path


def check_python():
    """Check Python version"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        sys.exit(1)
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor}")


def install_dependencies():
    """Install required packages"""
    print("\nInstalling dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            "jinja2", "-q"
        ])
        print("✓ jinja2 installed")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)


def run_demo():
    """Run the demo"""
    print("\n" + "="*70)
    print("Running AIGen Demo")
    print("="*70 + "\n")
    
    try:
        subprocess.check_call([sys.executable, "demo.py"])
    except subprocess.CalledProcessError:
        print("❌ Demo failed")
        sys.exit(1)


def main():
    print("="*70)
    print("AIGen Quick Start")
    print("="*70 + "\n")
    
    # Check Python
    check_python()
    
    # Install dependencies
    install_dependencies()
    
    # Run demo
    run_demo()
    
    # Success
    print("\n" + "="*70)
    print("✅ AIGen Demo Complete!")
    print("="*70 + "\n")
    print("Next steps:")
    print("  1. Examine generated code in generated_pipelines/")
    print("  2. Review README.md for detailed documentation")
    print("  3. Customize templates/ for your use case")
    print("  4. Integrate with real GPT-5 API")
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    main()
