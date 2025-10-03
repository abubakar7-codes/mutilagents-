#!/usr/bin/env python3
"""
AI Travel Planner Startup Script
Starts both backend and frontend services
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import streamlit
        import crewai
        import google.generativeai
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def start_backend():
    """Start the FastAPI backend"""
    print("🚀 Starting backend server...")
    backend_dir = Path(__file__).parent / "backend"
    
    try:
        # Start backend in a separate process
        backend_process = subprocess.Popen(
            [sys.executable, "main.py"],
            cwd=backend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait a moment for the server to start
        time.sleep(3)
        
        if backend_process.poll() is None:
            print("✅ Backend server started successfully")
            return backend_process
        else:
            print("❌ Backend server failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return None

def start_frontend():
    """Start the Streamlit frontend"""
    print("🎨 Starting frontend server...")
    frontend_dir = Path(__file__).parent / "frontend"
    
    try:
        # Start frontend in a separate process
        frontend_process = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app.py"],
            cwd=frontend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait a moment for the server to start
        time.sleep(3)
        
        if frontend_process.poll() is None:
            print("✅ Frontend server started successfully")
            return frontend_process
        else:
            print("❌ Frontend server failed to start")
            return None
            
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        return None

def main():
    """Main startup function"""
    print("🌟 AI Travel Planner Startup")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check for environment file
    env_file = Path(__file__).parent / ".env"
    if not env_file.exists():
        print("⚠️  .env file not found. Please copy .env.example to .env and configure your Gemini API key.")
        print("   cp .env.example .env")
        print("   Then edit .env with your Gemini API key")
        sys.exit(1)
    
    # Start services
    backend_process = start_backend()
    if not backend_process:
        print("❌ Cannot start without backend. Exiting.")
        sys.exit(1)
    
    frontend_process = start_frontend()
    if not frontend_process:
        print("❌ Cannot start without frontend. Exiting.")
        backend_process.terminate()
        sys.exit(1)
    
    print("\n🎉 AI Travel Planner is running with Gemini Flash 2.5!")
    print("📊 Backend API: http://localhost:8001")
    print("🎨 Frontend UI: http://localhost:8502")
    print("\nPress Ctrl+C to stop all services")
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down services...")
        backend_process.terminate()
        frontend_process.terminate()
        print("✅ All services stopped")

if __name__ == "__main__":
    main()
