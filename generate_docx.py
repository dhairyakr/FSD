#!/usr/bin/env python3

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from datetime import datetime

# Create a new Document
doc = Document()

# Add title
title = doc.add_heading('CustomNPMProject - Project Report', level=0)
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# Executive Summary
doc.add_heading('Executive Summary', level=1)
doc.add_paragraph(
    'CustomNPMProject is a full-stack Student Team Management System that provides a web-based platform for managing team members with features for adding, viewing, editing, and deleting member information. The application combines a React-based frontend with an Express.js backend and MongoDB database.'
)

# Project Overview
doc.add_heading('Project Overview', level=1)

doc.add_heading('Purpose', level=2)
doc.add_paragraph(
    'A professional team collaboration platform designed to streamline member management operations with an intuitive user interface and robust backend API.'
)

doc.add_heading('Application Type', level=2)
doc.add_paragraph('Full-Stack Web Application (MERN Stack)', style='List Bullet')
doc.add_paragraph('Frontend: React with React Router', style='List Bullet')
doc.add_paragraph('Backend: Express.js', style='List Bullet')
doc.add_paragraph('Database: MongoDB', style='List Bullet')

# Technology Stack
doc.add_heading('Technology Stack', level=1)

doc.add_heading('Backend Dependencies', level=2)
table = doc.add_table(rows=9, cols=3)
table.style = 'Light Grid Accent 1'
header_cells = table.rows[0].cells
header_cells[0].text = 'Package'
header_cells[1].text = 'Version'
header_cells[2].text = 'Purpose'

packages = [
    ('express', '^5.2.1', 'Web framework for Node.js'),
    ('mongoose', '^9.4.1', 'MongoDB object modeling'),
    ('cors', '^2.8.6', 'Cross-Origin Resource Sharing'),
    ('multer', '^2.1.1', 'File upload handling'),
    ('axios', '^1.13.6', 'HTTP client'),
    ('chalk', '^4.1.2', 'Terminal string styling'),
    ('concurrently', '^9.2.1', 'Run multiple processes simultaneously'),
    ('moment', '^2.30.1', 'Date/time manipulation'),
]

for i, (pkg, ver, purpose) in enumerate(packages, 1):
    cells = table.rows[i].cells
    cells[0].text = pkg
    cells[1].text = ver
    cells[2].text = purpose

doc.add_heading('Backend Dev Dependencies', level=2)
doc.add_paragraph('nodemon (^3.1.14) - Auto-restart server during development', style='List Bullet')

doc.add_heading('Frontend Dependencies', level=2)
table2 = doc.add_table(rows=7, cols=3)
table2.style = 'Light Grid Accent 1'
header_cells = table2.rows[0].cells
header_cells[0].text = 'Package'
header_cells[1].text = 'Version'
header_cells[2].text = 'Purpose'

frontend_packages = [
    ('react', '^19.2.5', 'UI framework'),
    ('react-dom', '^19.2.5', 'React DOM rendering'),
    ('react-router-dom', '^7.14.1', 'Client-side routing'),
    ('axios', '^1.15.1', 'HTTP client'),
    ('react-icons', '^5.6.0', 'Icon library'),
    ('react-scripts', '5.0.1', 'Create React App build tools'),
]

for i, (pkg, ver, purpose) in enumerate(frontend_packages, 1):
    cells = table2.rows[i].cells
    cells[0].text = pkg
    cells[1].text = ver
    cells[2].text = purpose

# Project Structure
doc.add_heading('Project Structure', level=1)
structure_text = """
CustomNPMProject/
├── server.js                 # Main Express server
├── index.js                  # Utility script (Student CRUD operations)
├── db.js                     # MongoDB connection configuration
├── Member.js                 # Member data model
├── Student.js                # Student data model
├── seed.js                   # Database seeding script
├── package.json              # Server dependencies
├── uploads/                  # Member profile images directory
├── client/                   # React frontend application
│   ├── package.json
│   ├── public/
│   │   ├── index.html
│   │   ├── manifest.json
│   │   └── robots.txt
│   └── src/
│       ├── App.js
│       ├── App.css
│       ├── index.js
│       ├── App.test.js
│       ├── index.css
│       ├── setupTests.js
│       ├── reportWebVitals.js
│       └── components/
│           ├── Home.js / Home.css
│           ├── ViewMembers.js / ViewMembers.css
│           ├── AddMember.js / AddMember.css
│           ├── MemberDetails.js / MemberDetails.css
│           └── EditMember.js / EditMember.css
"""
doc.add_paragraph(structure_text, style='Normal')

# Database Models
doc.add_heading('Database Models', level=1)

doc.add_heading('Member Model', level=2)
doc.add_paragraph('Stores team member information with profile images.')
doc.add_heading('Schema:', level=3)
member_schema = """
name: String (required)
role: String (required)
email: String (required, unique)
contact: String (required)
image: String (filename of uploaded image)
createdAt: Date (default: now)
"""
doc.add_paragraph(member_schema, style='Normal')

doc.add_heading('Student Model', level=2)
doc.add_paragraph('Stores student information (legacy/secondary data model).')
doc.add_heading('Schema:', level=3)
student_schema = """
name: String (required)
age: Number (required)
grade: String (required)
email: String (required, unique)
createdAt: Date (default: now)
"""
doc.add_paragraph(student_schema, style='Normal')

# API Endpoints
doc.add_heading('API Endpoints', level=1)
doc.add_paragraph('Base URL: http://localhost:8000/api', style='Normal')

api_table = doc.add_table(rows=6, cols=4)
api_table.style = 'Light Grid Accent 1'
api_header = api_table.rows[0].cells
api_header[0].text = 'Method'
api_header[1].text = 'Endpoint'
api_header[2].text = 'Description'
api_header[3].text = 'Payload'

endpoints = [
    ('GET', '/members', 'Retrieve all members', '-'),
    ('POST', '/members', 'Add new member with image', 'name, role, email, contact, image (file)'),
    ('GET', '/members/:id', 'Get single member by ID', '-'),
    ('PUT', '/members/:id', 'Update member details', 'name, role, email, contact, image (optional)'),
    ('DELETE', '/members/:id', 'Delete member by ID', '-'),
]

for i, (method, endpoint, desc, payload) in enumerate(endpoints, 1):
    cells = api_table.rows[i].cells
    cells[0].text = method
    cells[1].text = endpoint
    cells[2].text = desc
    cells[3].text = payload

doc.add_heading('File Upload', level=2)
doc.add_paragraph('Endpoint: POST /api/members', style='List Bullet')
doc.add_paragraph('Images stored with timestamp filename', style='List Bullet')
doc.add_paragraph('Storage: /uploads directory', style='List Bullet')
doc.add_paragraph('Static Route: /uploads/ serves image files', style='List Bullet')

# Frontend Components
doc.add_heading('Frontend Components', level=1)

doc.add_heading('Routing Structure', level=2)
doc.add_paragraph('/ - Home page', style='List Bullet')
doc.add_paragraph('/add-member - Add new member form', style='List Bullet')
doc.add_paragraph('/view-members - List all members', style='List Bullet')
doc.add_paragraph('/member/:id - View member details', style='List Bullet')
doc.add_paragraph('/edit-member/:id - Edit member information', style='List Bullet')

doc.add_heading('Components', level=2)
doc.add_paragraph('Home - Landing page with platform introduction', style='List Bullet')
doc.add_paragraph('AddMember - Form to add new team members with image upload', style='List Bullet')
doc.add_paragraph('ViewMembers - Display list of all members', style='List Bullet')
doc.add_paragraph('MemberDetails - View detailed information for a member', style='List Bullet')
doc.add_paragraph('EditMember - Update member profile', style='List Bullet')

# Development & Deployment
doc.add_heading('Development & Deployment', level=1)

doc.add_heading('Available Scripts', level=2)

doc.add_heading('Server-side:', level=3)
doc.add_paragraph('npm start - Start production server', style='List Bullet')
doc.add_paragraph('npm run dev - Start with nodemon (auto-reload)', style='List Bullet')
doc.add_paragraph('npm run client - Start React client', style='List Bullet')
doc.add_paragraph('npm run clientinstall - Install client dependencies', style='List Bullet')
doc.add_paragraph('npm run dev-full - Run server and client concurrently', style='List Bullet')

doc.add_heading('Client-side:', level=3)
doc.add_paragraph('npm start - Start development server (port 3000)', style='List Bullet')
doc.add_paragraph('npm run build - Build optimized production bundle', style='List Bullet')
doc.add_paragraph('npm test - Run test suite', style='List Bullet')
doc.add_paragraph('npm run eject - Eject from Create React App (irreversible)', style='List Bullet')

doc.add_heading('Configuration', level=2)
doc.add_paragraph('Server Port: 8000 (default) or process.env.PORT', style='List Bullet')
doc.add_paragraph('Client Port: 3000', style='List Bullet')
doc.add_paragraph('Database: MongoDB (localhost:27017/studentDB)', style='List Bullet')
doc.add_paragraph('CORS: Enabled for cross-origin requests', style='List Bullet')
doc.add_paragraph('File Storage: Disk storage in /uploads directory', style='List Bullet')

# Features
doc.add_heading('Features', level=1)

doc.add_heading('Member Management', level=2)
doc.add_paragraph('Create new team members with profiles', style='List Bullet')
doc.add_paragraph('Upload member profile images', style='List Bullet')
doc.add_paragraph('View all members in list view', style='List Bullet')
doc.add_paragraph('View detailed member information', style='List Bullet')
doc.add_paragraph('Edit member details', style='List Bullet')
doc.add_paragraph('Delete members from system', style='List Bullet')

doc.add_heading('File Upload Handling', level=2)
doc.add_paragraph('Image upload with multer', style='List Bullet')
doc.add_paragraph('Automatic filename with timestamp', style='List Bullet')
doc.add_paragraph('Static file serving for uploaded images', style='List Bullet')

doc.add_heading('Data Validation', level=2)
doc.add_paragraph('Required field validation', style='List Bullet')
doc.add_paragraph('Unique email constraints', style='List Bullet')
doc.add_paragraph('MongoDB schema validation', style='List Bullet')

doc.add_heading('Error Handling', level=2)
doc.add_paragraph('Comprehensive error messages', style='List Bullet')
doc.add_paragraph('HTTP status codes', style='List Bullet')
doc.add_paragraph('Database error logging', style='List Bullet')

doc.add_heading('Development Experience', level=2)
doc.add_paragraph('Auto-reload with nodemon', style='List Bullet')
doc.add_paragraph('Concurrent server/client startup', style='List Bullet')
doc.add_paragraph('Color-coded console output (chalk)', style='List Bullet')

# Installation & Setup
doc.add_heading('Installation & Setup', level=1)

doc.add_heading('Prerequisites', level=2)
doc.add_paragraph('Node.js 14+', style='List Bullet')
doc.add_paragraph('MongoDB (local or Atlas)', style='List Bullet')
doc.add_paragraph('npm package manager', style='List Bullet')

doc.add_heading('Steps', level=2)
setup_text = """
1. Install server dependencies
   npm install

2. Install client dependencies
   npm run clientinstall

3. Configure MongoDB (update db.js if using Atlas)

4. Start in development mode
   npm run dev-full

Server: http://localhost:8000
Client: http://localhost:3000
"""
doc.add_paragraph(setup_text, style='Normal')

# Project Statistics
doc.add_heading('Project Statistics', level=1)
stats_table = doc.add_table(rows=8, cols=2)
stats_table.style = 'Light Grid Accent 1'
stats_header = stats_table.rows[0].cells
stats_header[0].text = 'Metric'
stats_header[1].text = 'Value'

stats = [
    ('Backend Dependencies', '8 packages'),
    ('Frontend Dependencies', '9 packages'),
    ('Dev Dependencies', '1 package'),
    ('API Endpoints', '5 routes'),
    ('Frontend Routes', '5 pages'),
    ('Database Collections', '2 models'),
    ('React Components', '5 components'),
]

for i, (metric, value) in enumerate(stats, 1):
    cells = stats_table.rows[i].cells
    cells[0].text = metric
    cells[1].text = value

# Code Quality
doc.add_heading('Code Quality', level=1)

doc.add_heading('Testing', level=2)
doc.add_paragraph('Jest testing framework integrated', style='List Bullet')
doc.add_paragraph('React Testing Library for component tests', style='List Bullet')
doc.add_paragraph('Test files: App.test.js, setupTests.js', style='List Bullet')

doc.add_heading('Styling', level=2)
doc.add_paragraph('Individual CSS files per component', style='List Bullet')
doc.add_paragraph('Global CSS styling (App.css, index.css)', style='List Bullet')
doc.add_paragraph('Responsive design structure', style='List Bullet')

# Notes & Recommendations
doc.add_heading('Notes & Recommendations', level=1)

doc.add_heading('Current Status', level=2)
doc.add_paragraph('Full CRUD operations for members implemented', style='List Bullet')
doc.add_paragraph('Image upload functionality working', style='List Bullet')
doc.add_paragraph('Responsive frontend with routing', style='List Bullet')
doc.add_paragraph('MongoDB integration complete', style='List Bullet')

doc.add_heading('Potential Enhancements', level=2)
enhancements = [
    'Authentication - Add user authentication and authorization',
    'Validation - Implement frontend input validation',
    'Search/Filter - Add member search and filtering capabilities',
    'Pagination - Implement pagination for large member lists',
    'Testing - Expand test coverage',
    'API Documentation - Add Swagger/OpenAPI documentation',
    'Error Boundaries - Add React error boundaries for better error handling',
    'Performance - Implement caching strategies',
    'Logging - Add comprehensive logging system',
    'Deployment - Containerize with Docker for easy deployment',
]
for i, enhancement in enumerate(enhancements, 1):
    doc.add_paragraph(f'{i}. {enhancement}', style='List Number')

doc.add_heading('Security Considerations', level=2)
doc.add_paragraph('Enable rate limiting', style='List Bullet')
doc.add_paragraph('Implement input sanitization', style='List Bullet')
doc.add_paragraph('Add request validation middleware', style='List Bullet')
doc.add_paragraph('Use environment variables for sensitive data', style='List Bullet')
doc.add_paragraph('Implement file upload restrictions (size, type)', style='List Bullet')
doc.add_paragraph('Add HTTPS in production', style='List Bullet')

# Database Connection
doc.add_heading('Database Connection', level=1)

doc.add_heading('Current Configuration:', level=2)
doc.add_paragraph('mongodb://localhost:27017/studentDB', style='Normal')

doc.add_heading('For MongoDB Atlas:', level=2)
doc.add_paragraph('Replace connection string in db.js with:', style='Normal')
doc.add_paragraph('mongodb+srv://username:password@cluster.mongodb.net/studentDB?retryWrites=true&w=majority', style='Normal')

# Support
doc.add_heading('Support', level=1)
doc.add_paragraph('For issues or improvements, refer to the following files:', style='Normal')
doc.add_paragraph('Server Logic: server.js', style='List Bullet')
doc.add_paragraph('Database Setup: db.js', style='List Bullet')
doc.add_paragraph('Data Models: Member.js, Student.js', style='List Bullet')
doc.add_paragraph('Frontend App: client/src/App.js', style='List Bullet')

# Footer
doc.add_paragraph()
footer_para = doc.add_paragraph()
footer_para.add_run(f'Report Generated: April 24, 2026\n').bold = True
footer_para.add_run('Project Version: 1.0.0').bold = True

# Save the document
output_path = '/Users/dhairya/CustomNPMProject/PROJECT_REPORT.docx'
doc.save(output_path)
print(f'✓ Word document created successfully: {output_path}')
