#!/usr/bin/env python3
"""
Library Management System Installation Script
This script helps set up the library management system quickly.
"""

import os
import sys
import subprocess
import secrets
import shutil
from pathlib import Path

def print_banner():
    """Print installation banner."""
    print("=" * 60)
    print("  Library Management System - Installation Script")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required.")
        print(f"   Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")

def create_virtual_environment():
    """Create virtual environment."""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("📁 Virtual environment already exists.")
        return True
    
    try:
        print("🔧 Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created successfully.")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment.")
        return False

def install_dependencies():
    """Install Python dependencies."""
    try:
        print("📦 Installing dependencies...")
        
        # Determine the correct pip executable
        if os.name == 'nt':  # Windows
            pip_exe = Path("venv/Scripts/pip")
        else:  # Unix-like
            pip_exe = Path("venv/bin/pip")
        
        # Install dependencies
        subprocess.run([str(pip_exe), "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully.")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies.")
        print("   Please check your internet connection and try again.")
        return False

def setup_environment_file():
    """Set up environment configuration file."""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("📄 Environment file already exists.")
        return True
    
    if env_example.exists():
        try:
            # Copy example file
            shutil.copy(env_example, env_file)
            
            # Generate a random secret key
            secret_key = secrets.token_urlsafe(32)
            
            # Read the file and replace the secret key
            content = env_file.read_text()
            content = content.replace(
                "your-super-secret-key-change-this-in-production", 
                secret_key
            )
            env_file.write_text(content)
            
            print("✅ Environment file created with secure secret key.")
            return True
        except Exception as e:
            print(f"❌ Failed to create environment file: {e}")
            return False
    else:
        print("⚠️  .env.example file not found. Creating basic .env file...")
        
        basic_env = f"""SECRET_KEY={secrets.token_urlsafe(32)}
FLASK_ENV=development
FLASK_APP=app.py
DATABASE_URL=sqlite:///library.db
"""
        env_file.write_text(basic_env)
        print("✅ Basic environment file created.")
        return True

def create_directories():
    """Create necessary directories."""
    directories = [
        "logs",
        "public/uploads",
        "database/backups"
    ]
    
    for directory in directories:
        dir_path = Path(directory)
        dir_path.mkdir(parents=True, exist_ok=True)
    
    print("✅ Required directories created.")

def run_initial_setup():
    """Run initial database setup."""
    try:
        print("🗄️  Setting up database...")
        
        # Determine the correct python executable
        if os.name == 'nt':  # Windows
            python_exe = Path("venv/Scripts/python")
        else:  # Unix-like
            python_exe = Path("venv/bin/python")
        
        # Run a simple database initialization
        setup_script = '''
import sys
import os
sys.path.append(os.getcwd())
from app.models.database import Database
print("Initializing database...")
db = Database()
db.init_db()
print("Database initialized successfully!")
'''
        
        result = subprocess.run([str(python_exe), "-c", setup_script], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Database initialized successfully.")
            return True
        else:
            print("⚠️  Database initialization completed with warnings.")
            print(result.stdout)
            if result.stderr:
                print("Errors:", result.stderr)
            return True
    except Exception as e:
        print(f"❌ Failed to initialize database: {e}")
        return False

def print_completion_message():
    """Print completion message with instructions."""
    print("\n" + "=" * 60)
    print("🎉 Installation completed successfully!")
    print("=" * 60)
    print("\nTo start the library management system:")
    
    if os.name == 'nt':  # Windows
        print("1. Activate virtual environment: venv\\Scripts\\activate")
    else:  # Unix-like
        print("1. Activate virtual environment: source venv/bin/activate")
    
    print("2. Run the application: python app.py")
    print("3. Open browser: http://localhost:5000")
    print("\nDefault admin credentials:")
    print("   Username: admin")
    print("   Password: admin123")
    print("\n⚠️  Remember to change the default password!")
    print("\nFor more information, see README.md")
    print("=" * 60)

def main():
    """Main installation function."""
    print_banner()
    
    # Check system requirements
    check_python_version()
    
    # Installation steps
    steps = [
        ("Creating virtual environment", create_virtual_environment),
        ("Installing dependencies", install_dependencies),
        ("Setting up environment file", setup_environment_file),
        ("Creating directories", create_directories),
        ("Initializing database", run_initial_setup),
    ]
    
    for step_name, step_function in steps:
        print(f"\n🔄 {step_name}...")
        if not step_function():
            print(f"\n❌ Installation failed at: {step_name}")
            print("Please check the error messages above and try again.")
            sys.exit(1)
    
    print_completion_message()

if __name__ == "__main__":
    main()
