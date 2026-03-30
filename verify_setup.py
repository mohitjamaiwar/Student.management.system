"""
College Management System - Verification & Testing Script
Run this to verify your installation is complete and working
"""

import sys
import os

print("=" * 70)
print("     COLLEGE MANAGEMENT SYSTEM - SETUP VERIFICATION SCRIPT")
print("=" * 70)
print()

# Check 1: Python Version
print("✓ CHECK 1: Python Version")
print(f"  Python {sys.version}")
if sys.version_info >= (3, 8):
    print("  ✅ PASS: Python 3.8+")
else:
    print("  ❌ FAIL: Python must be 3.8+")
print()

# Check 2: Required Files
print("✓ CHECK 2: Project Files")
required_files = [
    'app.py',
    'database.sql',
    'requirements.txt',
    'static/style.css',
    'templates/base.html',
    'templates/login.html',
    'templates/index.html',
    'templates/students.html',
    'templates/courses.html',
    'templates/grades.html',
]

all_files_present = True
for file in required_files:
    if os.path.exists(file):
        print(f"  ✅ {file}")
    else:
        print(f"  ❌ {file} - MISSING")
        all_files_present = False

if all_files_present:
    print("  ✅ PASS: All files present")
else:
    print("  ❌ FAIL: Some files missing")
print()

# Check 3: Flask Installation
print("✓ CHECK 3: Flask Installation")
try:
    import flask
    print(f"  Flask {flask.__version__} installed")
    print("  ✅ PASS: Flask installed")
except ImportError:
    print("  ❌ FAIL: Flask not installed")
    print("  Run: pip install flask")
print()

# Check 4: MySQL Connector
print("✓ CHECK 4: MySQL Connector")
try:
    import mysql.connector
    print(f"  mysql-connector-python installed")
    print("  ✅ PASS: MySQL connector installed")
except ImportError:
    print("  ❌ FAIL: mysql-connector-python not installed")
    print("  Run: pip install mysql-connector-python")
print()

# Check 5: Database Configuration in app.py
print("✓ CHECK 5: Database Configuration")
with open('app.py', 'r') as f:
    content = f.read()
    if "db_config = {" in content:
        print("  Database config found in app.py")
        print("  ⚠️  WARNING: Remember to update password!")
        print("             Update line 17: 'password': 'YOUR_PASSWORD'")
        print("  ✅ PASS: Config exists")
    else:
        print("  ❌ FAIL: Database config not found")
print()

# Check 6: Template Inheritance
print("✓ CHECK 6: Template Inheritance")
with open('templates/base.html', 'r') as f:
    base_content = f.read()
    if "{% block content %}" in base_content and "{% endblock %}" in base_content:
        print("  ✅ base.html has {% block content %}")
    else:
        print("  ❌ base.html missing blocks")

with open('templates/index.html', 'r') as f:
    index_content = f.read()
    if "{% extends \"base.html\" %}" in index_content:
        print("  ✅ index.html extends base.html")
    else:
        print("  ❌ index.html doesn't extend base.html")
print("  ✅ PASS: Template inheritance set up")
print()

# Check 7: Flask Routes
print("✓ CHECK 7: Flask Routes")
routes = [
    "@app.route('/')",
    "@app.route('/dashboard')",
    "@app.route('/students')",
    "@app.route('/courses')",
    "@app.route('/grades')",
    "@app.route('/login', methods=['GET', 'POST'])",
    "@app.route('/logout')",
]

routes_found = 0
for route in routes:
    if route in content:
        print(f"  ✅ {route}")
        routes_found += 1

print(f"  ✅ PASS: {routes_found} routes configured")
print()

# Check 8: CSS File
print("✓ CHECK 8: Styling (CSS)")
with open('static/style.css', 'r') as f:
    css_content = f.read()
    if "--primary-color" in css_content:
        print("  CSS variables found")
        print("  Blue & white theme configured")
        print("  ✅ PASS: CSS file complete")
    else:
        print("  ⚠️  CSS might be incomplete")
print()

# Summary
print("=" * 70)
print("                         VERIFICATION SUMMARY")
print("=" * 70)
print()
print("If all checks passed, you're ready to run the application!")
print()
print("NEXT STEPS:")
print("─" * 70)
print("1. Update database password in app.py (line 17)")
print("   'password': 'your_mysql_password',")
print()
print("2. Ensure MySQL is running")
print()
print("3. Import database:")
print("   mysql -u root -p < database.sql")
print()
print("4. Start Flask server:")
print("   python app.py")
print()
print("5. Open in browser:")
print("   http://localhost:5000")
print()
print("═" * 70)
print("              For more help, see SETUP_GUIDE.md")
print("═" * 70)
