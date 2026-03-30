# College Management System

A comprehensive Flask-based college management system with role-based access control, student management, course tracking, and grade management.

## Features

- **User Authentication**: Secure login with session management
- **Remember Me**: 30-day persistent session option
- **Session Timeout**: Automatic logout after 30 minutes of inactivity
- **Role-Based Access Control**: 
  - Admin: Full access to all features
  - Staff: Can manage students, courses, and grades
  - Student: Read-only access to personal grades
- **Student Management**: Add, edit, and delete student records
- **Course Management**: Manage courses and course details
- **Grade Tracking**: Record and manage student grades
- **Subject-Wise Results**: Matrix view of student grades across all courses
- **Dashboard**: Overview of system statistics

## Project Structure

```
Student.management.system/
├── app.py                 # Main Flask application
├── database.sql          # MySQL database schema and seed data
├── requirements.txt      # Python dependencies
├── verify_setup.py       # Setup verification script
├── static/
│   └── style.css         # Application styling
└── templates/
    ├── base.html         # Base template with sidebar navigation
    ├── login.html        # Login page
    ├── dashboard.html    # Dashboard with statistics
    ├── students.html     # Student management page
    ├── courses.html      # Course management page
    ├── grades.html       # Subject-wise results sheet
    ├── add_student.html  # Add/Edit student form
    ├── add_course.html   # Add/Edit course form
    ├── add_grade.html    # Add/Edit grade form
    ├── edit_student.html # Edit student page
    ├── 404.html          # 404 error page
    ├── 500.html          # 500 error page
    └── index.html        # Welcome page
```

## Requirements

- Python 3.7+
- Flask 2.3.3
- mysql-connector-python 8.0.33
- MySQL 5.7+

## Installation

1. **Clone the repository**:
```bash
git clone <your-repo-url>
cd Student.management.system
```

2. **Create a virtual environment**:
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up the database**:
```bash
mysql -u root -p < database.sql
```

## Configuration

Edit `app.py` to configure:
- Database connection credentials
- Secret key for session management
- Session timeout duration

## Running the Application

1. **Start the Flask application**:
```bash
python app.py
```

2. **Access the application**:
Open your browser and go to `http://localhost:5000`

## Default Login Credentials

| Username | Password | Role |
|----------|----------|------|
| admin | password123 | admin |
| staff1 | password123 | staff |
| student1 | password123 | student |

**Note**: Change these credentials in production.

## Database

The application uses MySQL with the following tables:
- `students`: Student records (50 students with Indian names)
- `courses`: Course information (5 courses)
- `grades`: Student grades (250 grade records)
- `users`: User authentication and roles

## Features in Detail

### Authentication
- Secure password hashing using SHA-256
- Session-based authentication
- Remember me functionality (30-day persistent sessions)
- Automatic session timeout (30 minutes of inactivity)

### Role-Based Access Control
- Admin: Full system access
- Staff: Can manage students, courses, and grades
- Student: View-only access to personal information and grades

### Data Management
- CRUD operations for students, courses, and grades
- Validation of input data
- Foreign key constraints for data integrity

### Results Display
- Subject-wise matrix view of grades
- Average marks calculation per student
- Grade distribution visualization

## Security Considerations

- Passwords are hashed using SHA-256
- Session tokens are securely stored
- CSRF protection enabled
- SQL injection prevention via parameterized queries
- Role-based access control on backend and frontend

**For production deployment**:
- Use strong secret keys
- Enable HTTPS
- Use environment variables for sensitive data
- Implement proper password hashing (bcrypt/werkzeug)
- Add rate limiting
- Implement comprehensive logging

## Contributing

Feel free to submit issues and enhancement requests.

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please open an issue in the repository.

---

**Created**: March 2024
**Last Updated**: March 2026
