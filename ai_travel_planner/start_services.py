#!/usr/bin/env python3
"""
Startup script for AI Travel Planner services
"""
import subprocess
import sys
import os
import time
import requests
from pathlib import Path

def check_docker():
    """Check if Docker is available"""
    try:
        subprocess.run(["docker", "--version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def start_with_docker():
    """Start services using Docker Compose"""
    print("🐳 Starting services with Docker Compose...")
    
    try:
        # Start services in background
        subprocess.run([
            "docker-compose", "up", "-d", "--build"
        ], check=True)
        
        print("✅ Services started with Docker Compose")
        print("   Backend: http://localhost:8000")
        print("   Frontend: http://localhost:8502")
        print("   Database: localhost:5432")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start with Docker: {e}")
        return False

def start_backend_locally():
    """Start backend locally"""
    print("🚀 Starting backend locally...")
    
    backend_dir = Path(__file__).parent / "backend"
    os.chdir(backend_dir)
    
    try:
        subprocess.Popen([
            sys.executable, "main.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        print("✅ Backend started locally on http://localhost:8000")
        return True
    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return False

def start_frontend_locally():
    """Start frontend locally"""
    print("🎨 Starting frontend locally...")
    
    frontend_dir = Path(__file__).parent / "frontend"
    os.chdir(frontend_dir)
    
    try:
        # Set environment variable for local development
        env = os.environ.copy()
        env["API_BASE_URL"] = "http://localhost:8000"
        
        subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "app.py", 
            "--server.port", "8501", "--server.address", "0.0.0.0"
        ], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        print("✅ Frontend started locally on http://localhost:8501")
        return True
    except Exception as e:
        print(f"❌ Failed to start frontend: {e}")
        return False

def wait_for_backend(max_attempts=30):
    """Wait for backend to be ready"""
    print("⏳ Waiting for backend to be ready...")
    
    for attempt in range(max_attempts):
        try:
            response = requests.get("http://localhost:8000/", timeout=2)
            if response.status_code == 200:
                print("✅ Backend is ready!")
                return True
        except requests.exceptions.RequestException:
            pass
        
        time.sleep(1)
        print(f"   Attempt {attempt + 1}/{max_attempts}...")
    
    print("❌ Backend did not become ready in time")
    return False

def main():
    print("🚀 AI Travel Planner Service Starter")
    print("=" * 50)
    
    # Check if Docker is available
    if check_docker():
        print("🐳 Docker detected - using Docker Compose")
        success = start_with_docker()
        
        if success:
            print("\n📋 Next steps:")
            print("   1. Wait a moment for services to start")
            print("   2. Open http://localhost:8502 in your browser")
            print("   3. Run 'python test_connection.py' to verify connection")
    else:
        print("🐍 Docker not available - starting services locally")
        
        # Start backend
        if start_backend_locally():
            # Wait for backend
            if wait_for_backend():
                # Start frontend
                start_frontend_locally()
                
                print("\n📋 Next steps:")
                print("   1. Open http://localhost:8501 in your browser")
                print("   2. Run 'python test_connection.py' to verify connection")
            else:
                print("❌ Cannot start frontend without backend")
        else:
            print("❌ Cannot start services locally")

if __name__ == "__main__":
    main()
