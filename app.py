"""
College Management System - Flask Application
Main application file with all routes and database operations
"""

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta
import re
import hashlib
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your_secret_key_change_this_in_production'
app.permanent_session_lifetime = timedelta(days=30)

SESSION_TIMEOUT_MINUTES = 30
REMEMBER_ME_TIMEOUT_DAYS = 30

# Database Configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Rootpass',  # Change this to your MySQL password
    'database': 'college_management'
}

# Utility function to get database connection
def get_db_connection():
    """Create and return a database connection"""
    try:
        connection = mysql.connector.connect(**db_config)
        return connection
    except Error as err:
        if err.errno == 2003:
            flash('Error: Cannot connect to database. Make sure MySQL is running.', 'error')
        else:
            flash(f'Database error: {err}', 'error')
        return None

# Utility function to calculate grade
def calculate_grade(marks):
    """Calculate grade based on marks"""
    marks = float(marks)
    if marks >= 90:
        return 'A'
    elif marks >= 75:
        return 'B'
    elif marks >= 60:
        return 'C'
    elif marks >= 50:
        return 'D'
    else:
        return 'F'

# Form Validation Functions
def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number (10 digits)"""
    return re.match(r'^\d{10}$', phone) is not None

def validate_marks(marks):
    """Validate marks (0-100)"""
    try:
        marks = float(marks)
        return 0 <= marks <= 100
    except ValueError:
        return False

def hash_password(password):
    """Return SHA-256 hash of plain text password"""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def get_subject_wise_results(connection, limit=None):
    """Return subject list and student-wise marks pivot table"""
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, course_code, course_name
        FROM courses
        ORDER BY course_code ASC
    """)
    subjects = cursor.fetchall()

    cursor.execute("""
        SELECT
            s.id AS student_id,
            s.name AS student_name,
            g.id AS grade_id,
            g.marks,
            g.grade,
            c.id AS course_id,
            c.course_code,
            c.course_name
        FROM students s
        LEFT JOIN grades g ON g.student_id = s.id
        LEFT JOIN courses c ON c.id = g.course_id
        ORDER BY LOWER(s.name) ASC, s.id ASC, c.course_code ASC
    """)
    raw_rows = cursor.fetchall()
    cursor.close()

    students_map = {}
    for row in raw_rows:
        sid = row['student_id']
        if sid not in students_map:
            students_map[sid] = {
                'student_id': sid,
                'student_name': row['student_name'],
                'marks_by_subject': {},
                'total_marks': 0,
                'record_count': 0,
                'average_marks': 0
            }

        if row['course_id'] is not None:
            students_map[sid]['marks_by_subject'][row['course_id']] = {
                'grade_id': row['grade_id'],
                'marks': row['marks'],
                'grade': row['grade']
            }

            if row['marks'] is not None:
                students_map[sid]['total_marks'] += float(row['marks'])
                students_map[sid]['record_count'] += 1

    results = list(students_map.values())

    for student in results:
        if student['record_count'] > 0:
            student['average_marks'] = round(student['total_marks'] / student['record_count'], 2)

    # Explicitly sort results by student ID ascending
    results.sort(key=lambda x: x['student_id'])

    if limit:
        results = results[:limit]

    return subjects, results


def require_roles(*allowed_roles):
    """Allow route access only to specific roles"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user_role = session.get('role')
            if user_role not in allowed_roles:
                flash('You do not have permission to perform this action.', 'error')
                return redirect(url_for('dashboard'))
            return func(*args, **kwargs)
        return wrapper
    return decorator


@app.before_request
def require_login():
    """Protect routes and enforce inactivity timeout"""
    public_endpoints = {'login', 'logout', 'static'}

    if request.endpoint is None:
        return

    if request.endpoint in public_endpoints:
        return

    if 'user_id' in session:
        now = datetime.utcnow()
        last_activity_str = session.get('last_activity_at')
        timeout_minutes = int(session.get('session_timeout_minutes', SESSION_TIMEOUT_MINUTES))

        if last_activity_str:
            try:
                last_activity = datetime.fromisoformat(last_activity_str)
                if now - last_activity > timedelta(minutes=timeout_minutes):
                    session.clear()
                    flash('Session expired due to inactivity. Please log in again.', 'warning')
                    return redirect(url_for('login'))
            except ValueError:
                session.clear()
                flash('Session expired. Please log in again.', 'warning')
                return redirect(url_for('login'))

        session['last_activity_at'] = now.isoformat()

    if 'user_id' not in session:
        flash('Please log in to continue.', 'warning')
        return redirect(url_for('login'))


@app.context_processor
def inject_user_context():
    """Expose current user details to templates"""
    return {
        'current_user': {
            'id': session.get('user_id'),
            'username': session.get('username'),
            'role': session.get('role'),
            'remember_me': session.get('remember_me', False)
        },
        'can_write': session.get('role') in ('admin', 'staff')
    }


# ==================== AUTH ROUTES ====================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Authenticate a user using MySQL stored credentials"""
    if session.get('user_id'):
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        remember_me = request.form.get('remember_me') == 'on'

        if not username or not password:
            flash('Username and password are required.', 'error')
            return render_template('login.html')

        connection = get_db_connection()
        if not connection:
            return render_template('login.html')

        cursor = None
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT id, username, password_hash, role
                FROM users
                WHERE username = %s AND is_active = 1
                LIMIT 1
            """, (username,))
            user = cursor.fetchone()

            if user and user['password_hash'] == hash_password(password):
                session.permanent = remember_me
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['role'] = user['role']
                session['remember_me'] = remember_me
                session['last_activity_at'] = datetime.utcnow().isoformat()
                session['session_timeout_minutes'] = (
                    REMEMBER_ME_TIMEOUT_DAYS * 24 * 60
                    if remember_me
                    else SESSION_TIMEOUT_MINUTES
                )
                flash(f"Welcome back, {user['username']}!", 'success')
                return redirect(url_for('dashboard'))

            flash('Invalid username or password.', 'error')
            return render_template('login.html')
        except Error as err:
            flash(f'Login failed: {err}', 'error')
            return render_template('login.html')
        finally:
            if cursor:
                cursor.close()
            connection.close()

    return render_template('login.html')


@app.route('/logout')
def logout():
    """Clear active session"""
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

# ==================== DASHBOARD ROUTES ====================

@app.route('/')
@app.route('/dashboard')
def dashboard():
    """Display dashboard with statistics"""
    connection = get_db_connection()
    if not connection:
        return render_template('dashboard.html', 
                             total_students=0, 
                             total_courses=0, 
                             average_grade=0,
                             subjects=[],
                             results=[])
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        # Get total students
        cursor.execute("SELECT COUNT(*) as count FROM students")
        total_students = cursor.fetchone()['count']
        
        # Get total courses
        cursor.execute("SELECT COUNT(*) as count FROM courses")
        total_courses = cursor.fetchone()['count']
        
        # Get average grade (convert A=4, B=3, C=2, D=1, F=0)
        cursor.execute("""
            SELECT AVG(
                CASE 
                    WHEN grade = 'A' THEN 4
                    WHEN grade = 'B' THEN 3
                    WHEN grade = 'C' THEN 2
                    WHEN grade = 'D' THEN 1
                    ELSE 0
                END
            ) as avg_grade_point
            FROM grades
        """)
        avg_result = cursor.fetchone()
        average_grade = round(avg_result['avg_grade_point'], 2) if avg_result['avg_grade_point'] else 0
        
        # Get subject-wise marks table (one row per student)
        subjects, results = get_subject_wise_results(connection, limit=10)
        
        cursor.close()
        connection.close()
        
        return render_template('dashboard.html',
                             total_students=total_students,
                             total_courses=total_courses,
                             average_grade=average_grade,
                             subjects=subjects,
                             results=results)
    
    except Error as err:
        flash(f'Error fetching dashboard data: {err}', 'error')
        return render_template('dashboard.html', 
                             total_students=0, 
                             total_courses=0, 
                             average_grade=0,
                             subjects=[],
                             results=[])

# ==================== STUDENT ROUTES ====================

@app.route('/students')
def students():
    """Display all students"""
    connection = get_db_connection()
    if not connection:
        return render_template('students.html', students=[])
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students ORDER BY id ASC")
        students_list = cursor.fetchall()
        cursor.close()
        connection.close()
        return render_template('students.html', students=students_list)
    except Error as err:
        flash(f'Error fetching students: {err}', 'error')
        return render_template('students.html', students=[])
@app.route('/add-student', methods=['GET', 'POST'])
@require_roles('admin', 'staff')
def add_student():
    """Add a new student"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        enrollment_date = request.form.get('enrollment_date')
        
        # Validation
        errors = []
        if not name or len(name) < 3:
            errors.append('Name must be at least 3 characters long')
        if not email or not validate_email(email):
            errors.append('Please enter a valid email address')
        if not phone or not validate_phone(phone):
            errors.append('Phone must be 10 digits')
        if not enrollment_date:
            errors.append('Enrollment date is required')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('add_student.html')
        
        connection = get_db_connection()
        if not connection:
            return render_template('add_student.html')
        
        try:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO students (name, email, phone, enrollment_date)
                VALUES (%s, %s, %s, %s)
            """, (name, email, phone, enrollment_date))
            connection.commit()
            flash('Student added successfully!', 'success')
            return redirect(url_for('students'))
        except Error as err:
            if 'Duplicate entry' in str(err):
                flash('Email already exists!', 'error')
            else:
                flash(f'Error adding student: {err}', 'error')
            return render_template('add_student.html')
        finally:
            cursor.close()
            connection.close()
    
    return render_template('add_student.html')

@app.route('/edit-student/<int:student_id>', methods=['GET', 'POST'])
@require_roles('admin', 'staff')
def edit_student(student_id):
    """Edit student details"""
    connection = get_db_connection()
    if not connection:
        return redirect(url_for('students'))
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        enrollment_date = request.form.get('enrollment_date')
        
        # Validation
        errors = []
        if not name or len(name) < 3:
            errors.append('Name must be at least 3 characters long')
        if not email or not validate_email(email):
            errors.append('Please enter a valid email address')
        if not phone or not validate_phone(phone):
            errors.append('Phone must be 10 digits')
        if not enrollment_date:
            errors.append('Enrollment date is required')
        
        if errors:
            for error in errors:
                flash(error, 'error')
        else:
            try:
                cursor = connection.cursor()
                cursor.execute("""
                    UPDATE students
                    SET name = %s, email = %s, phone = %s, enrollment_date = %s
                    WHERE id = %s
                """, (name, email, phone, enrollment_date, student_id))
                connection.commit()
                flash('Student updated successfully!', 'success')
                cursor.close()
                connection.close()
                return redirect(url_for('students'))
            except Error as err:
                if 'Duplicate entry' in str(err):
                    flash('Email already exists!', 'error')
                else:
                    flash(f'Error updating student: {err}', 'error')
        
        cursor.close()
        connection.close()
        return redirect(url_for('edit_student', student_id=student_id))
    
    # GET request - fetch student details
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
        student = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if not student:
            flash('Student not found!', 'error')
            return redirect(url_for('students'))
        
        return render_template('edit_student.html', student=student)
    except Error as err:
        flash(f'Error fetching student: {err}', 'error')
        return redirect(url_for('students'))

@app.route('/delete-student/<int:student_id>')
@require_roles('admin', 'staff')
def delete_student(student_id):
    """Delete a student"""
    connection = get_db_connection()
    if not connection:
        return redirect(url_for('students'))
    
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
        connection.commit()
        flash('Student deleted successfully!', 'success')
        cursor.close()
        connection.close()
    except Error as err:
        flash(f'Error deleting student: {err}', 'error')
    
    return redirect(url_for('students'))

# ==================== COURSE ROUTES ====================

@app.route('/courses')
def courses():
    """Display all courses"""
    connection = get_db_connection()
    if not connection:
        return render_template('courses.html', courses=[])
    
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM courses ORDER BY course_code ASC")
        courses_list = cursor.fetchall()
        cursor.close()
        connection.close()
        return render_template('courses.html', courses=courses_list)
    except Error as err:
        flash(f'Error fetching courses: {err}', 'error')
        return render_template('courses.html', courses=[])

@app.route('/add-course', methods=['GET', 'POST'])
@require_roles('admin', 'staff')
def add_course():
    """Add a new course"""
    if request.method == 'POST':
        course_code = request.form.get('course_code', '').strip().upper()
        course_name = request.form.get('course_name', '').strip()
        instructor = request.form.get('instructor', '').strip()
        credits = request.form.get('credits')
        description = request.form.get('description', '').strip()
        
        # Validation
        errors = []
        if not course_code or len(course_code) < 3:
            errors.append('Course code must be at least 3 characters')
        if not course_name or len(course_name) < 3:
            errors.append('Course name must be at least 3 characters')
        if not instructor or len(instructor) < 3:
            errors.append('Instructor name must be at least 3 characters')
        try:
            credits = int(credits)
            if credits < 1 or credits > 5:
                errors.append('Credits must be between 1 and 5')
        except ValueError:
            errors.append('Credits must be a number')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('add_course.html')
        
        connection = get_db_connection()
        if not connection:
            return render_template('add_course.html')
        
        try:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO courses (course_code, course_name, instructor, credits, description)
                VALUES (%s, %s, %s, %s, %s)
            """, (course_code, course_name, instructor, credits, description))
            connection.commit()
            flash('Course added successfully!', 'success')
            cursor.close()
            connection.close()
            return redirect(url_for('courses'))
        except Error as err:
            if 'Duplicate entry' in str(err):
                flash('Course code already exists!', 'error')
            else:
                flash(f'Error adding course: {err}', 'error')
            return render_template('add_course.html')
        finally:
            cursor.close()
            connection.close()
    
    return render_template('add_course.html')

@app.route('/delete-course/<int:course_id>')
@require_roles('admin', 'staff')
def delete_course(course_id):
    """Delete a course"""
    connection = get_db_connection()
    if not connection:
        return redirect(url_for('courses'))
    
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM courses WHERE id = %s", (course_id,))
        connection.commit()
        flash('Course deleted successfully!', 'success')
        cursor.close()
        connection.close()
    except Error as err:
        flash(f'Error deleting course: {err}', 'error')
    
    return redirect(url_for('courses'))

# ==================== GRADE ROUTES ====================

@app.route('/grades')
def grades():
    """Display subject-wise grade sheet"""
    connection = get_db_connection()
    if not connection:
        return render_template('grades.html', subjects=[], results=[])
    
    try:
        subjects, results = get_subject_wise_results(connection)
        connection.close()
        return render_template('grades.html', subjects=subjects, results=results)
    except Error as err:
        flash(f'Error fetching grades: {err}', 'error')
        return render_template('grades.html', subjects=[], results=[])

@app.route('/add-grade', methods=['GET', 'POST'])
@require_roles('admin', 'staff')
def add_grade():
    """Add or update grades for students"""
    connection = get_db_connection()
    if not connection:
        return render_template('add_grade.html', students=[], courses=[])
    
    # GET request - fetch students and courses
    if request.method == 'GET':
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT id, name FROM students ORDER BY name ASC")
            students_list = cursor.fetchall()
            cursor.execute("SELECT id, course_name, course_code FROM courses ORDER BY course_code ASC")
            courses_list = cursor.fetchall()
            cursor.close()
            connection.close()
            return render_template('add_grade.html', students=students_list, courses=courses_list)
        except Error as err:
            flash(f'Error fetching data: {err}', 'error')
            return render_template('add_grade.html', students=[], courses=[])
    
    # POST request - add/update grade
    student_id = request.form.get('student_id')
    course_id = request.form.get('course_id')
    marks = request.form.get('marks')
    
    # Validation
    errors = []
    try:
        student_id = int(student_id)
    except ValueError:
        errors.append('Please select a student')
    
    try:
        course_id = int(course_id)
    except ValueError:
        errors.append('Please select a course')
    
    if not validate_marks(marks):
        errors.append('Marks must be a number between 0 and 100')
    
    if errors:
        for error in errors:
            flash(error, 'error')
        # Re-fetch students and courses on error
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT id, name FROM students ORDER BY name ASC")
            students_list = cursor.fetchall()
            cursor.execute("SELECT id, course_name, course_code FROM courses ORDER BY course_code ASC")
            courses_list = cursor.fetchall()
            cursor.close()
            connection.close()
            return render_template('add_grade.html', students=students_list, courses=courses_list)
        except Error as err:
            return render_template('add_grade.html', students=[], courses=[])
    
    try:
        grade = calculate_grade(marks)
        cursor = connection.cursor()
        
        # Check if grade already exists
        cursor.execute("""
            SELECT id FROM grades WHERE student_id = %s AND course_id = %s
        """, (student_id, course_id))
        
        if cursor.fetchone():
            # Update existing grade
            cursor.execute("""
                UPDATE grades SET marks = %s, grade = %s WHERE student_id = %s AND course_id = %s
            """, (marks, grade, student_id, course_id))
            flash('Grade updated successfully!', 'success')
        else:
            # Insert new grade
            cursor.execute("""
                INSERT INTO grades (student_id, course_id, marks, grade)
                VALUES (%s, %s, %s, %s)
            """, (student_id, course_id, marks, grade))
            flash('Grade added successfully!', 'success')
        
        connection.commit()
        cursor.close()
        connection.close()
        return redirect(url_for('grades'))
    except Error as err:
        flash(f'Error adding grade: {err}', 'error')
        return redirect(url_for('add_grade'))

@app.route('/delete-grade/<int:grade_id>')
@require_roles('admin', 'staff')
def delete_grade(grade_id):
    """Delete a grade"""
    connection = get_db_connection()
    if not connection:
        return redirect(url_for('grades'))
    
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM grades WHERE id = %s", (grade_id,))
        connection.commit()
        flash('Grade deleted successfully!', 'success')
        cursor.close()
        connection.close()
    except Error as err:
        flash(f'Error deleting grade: {err}', 'error')
    
    return redirect(url_for('grades'))

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
