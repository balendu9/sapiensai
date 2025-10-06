#!/usr/bin/env python3
"""
Startup script for Render deployment
- Runs DB table creation
- Creates initial admin if needed
- Starts FastAPI app
"""

import os
from subprocess import run

# --- 1. Run create_admin.py ---
print("🔹 Running admin creation...")
run(["python", "create_admin.py"], check=True)

# --- 2. Start FastAPI ---
print("🔹 Starting FastAPI server...")
run([
    "uvicorn",
    "app.main:app",
    "--host", "0.0.0.0",
    "--port", os.getenv("PORT", "10000")
])
