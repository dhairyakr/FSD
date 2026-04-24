# CustomNPMProject - Project Report

---

## 📋 Executive Summary

**CustomNPMProject** is a full-stack Student Team Management System that provides a web-based platform for managing team members with features for adding, viewing, editing, and deleting member information. The application combines a React-based frontend with an Express.js backend and MongoDB database.

---

## 🎯 Project Overview

### Purpose
A professional team collaboration platform designed to streamline member management operations with an intuitive user interface and robust backend API.

### Application Type
- **Full-Stack Web Application** (MERN Stack)
- **Frontend**: React with React Router
- **Backend**: Express.js
- **Database**: MongoDB

---

## 🏗️ Technology Stack

### Backend Dependencies
| Package | Version | Purpose |
|---------|---------|---------|
| **express** | ^5.2.1 | Web framework for Node.js |
| **mongoose** | ^9.4.1 | MongoDB object modeling |
| **cors** | ^2.8.6 | Cross-Origin Resource Sharing |
| **multer** | ^2.1.1 | File upload handling |
| **axios** | ^1.13.6 | HTTP client |
| **chalk** | ^4.1.2 | Terminal string styling |
| **concurrently** | ^9.2.1 | Run multiple processes simultaneously |
| **moment** | ^2.30.1 | Date/time manipulation |

### Backend Dev Dependencies
- **nodemon** (^3.1.14) - Auto-restart server during development

### Frontend Dependencies
| Package | Version | Purpose |
|---------|---------|---------|
| **react** | ^19.2.5 | UI framework |
| **react-dom** | ^19.2.5 | React DOM rendering |
| **react-router-dom** | ^7.14.1 | Client-side routing |
| **axios** | ^1.15.1 | HTTP client |
| **react-icons** | ^5.6.0 | Icon library |
| **react-scripts** | 5.0.1 | Create React App build tools |

---

## 📁 Project Structure

```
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
│   ├── package.json          # Client dependencies
│   ├── public/               # Static files
│   │   ├── index.html
│   │   ├── manifest.json
│   │   └── robots.txt
│   └── src/                  # React source code
│       ├── App.js            # Root component
│       ├── App.css           # Global styles
│       ├── index.js          # React entry point
│       ├── App.test.js       # App tests
│       ├── index.css         # Global CSS
│       ├── setupTests.js     # Test configuration
│       ├── reportWebVitals.js
│       └── components/       # React components
│           ├── Home.js / Home.css
│           ├── ViewMembers.js / ViewMembers.css
│           ├── AddMember.js / AddMember.css
│           ├── MemberDetails.js / MemberDetails.css
│           └── EditMember.js / EditMember.css
```

---

## 🗄️ Database Models

### Member Model
Stores team member information with profile images.

**Schema:**
```javascript
{
  name: String (required),
  role: String (required),
  email: String (required, unique),
  contact: String (required),
  image: String (filename of uploaded image),
  createdAt: Date (default: now)
}
```

### Student Model
Stores student information (legacy/secondary data model).

**Schema:**
```javascript
{
  name: String (required),
  age: Number (required),
  grade: String (required),
  email: String (required, unique),
  createdAt: Date (default: now)
}
```

---

## 🔌 API Endpoints

### Base URL: `http://localhost:8000/api`

| Method | Endpoint | Description | Payload |
|--------|----------|-------------|---------|
| **GET** | `/members` | Retrieve all members | - |
| **POST** | `/members` | Add new member with image | `name`, `role`, `email`, `contact`, `image` (file) |
| **GET** | `/members/:id` | Get single member by ID | - |
| **PUT** | `/members/:id` | Update member details | `name`, `role`, `email`, `contact`, `image` (optional) |
| **DELETE** | `/members/:id` | Delete member by ID | - |

### File Upload
- Endpoint: `POST /api/members`
- Max File: Images stored with timestamp filename
- Storage: `/uploads` directory
- Static Route: `/uploads/` serves image files

---

## 🖥️ Frontend Components

### Routing Structure
- **`/`** - Home page
- **`/add-member`** - Add new member form
- **`/view-members`** - List all members
- **`/member/:id`** - View member details
- **`/edit-member/:id`** - Edit member information

### Components
1. **Home** - Landing page with platform introduction
2. **AddMember** - Form to add new team members with image upload
3. **ViewMembers** - Display list of all members
4. **MemberDetails** - View detailed information for a member
5. **EditMember** - Update member profile

---

## 🚀 Development & Deployment

### Available Scripts

**Server-side:**
```bash
npm start           # Start production server
npm run dev         # Start with nodemon (auto-reload)
npm run client      # Start React client
npm run clientinstall # Install client dependencies
npm run dev-full    # Run server and client concurrently
```

**Client-side:**
```bash
npm start           # Start development server (port 3000)
npm run build       # Build optimized production bundle
npm test            # Run test suite
npm run eject       # Eject from Create React App (irreversible)
```

### Configuration
- **Server Port**: 8000 (default) or `process.env.PORT`
- **Client Port**: 3000
- **Database**: MongoDB (localhost:27017/studentDB)
- **CORS**: Enabled for cross-origin requests
- **File Storage**: Disk storage in `/uploads` directory

---

## 🔐 Features

✅ **Member Management**
- Create new team members with profiles
- Upload member profile images
- View all members in list view
- View detailed member information
- Edit member details
- Delete members from system

✅ **File Upload Handling**
- Image upload with multer
- Automatic filename with timestamp
- Static file serving for uploaded images

✅ **Data Validation**
- Required field validation
- Unique email constraints
- MongoDB schema validation

✅ **Error Handling**
- Comprehensive error messages
- HTTP status codes
- Database error logging

✅ **Development Experience**
- Auto-reload with nodemon
- Concurrent server/client startup
- Color-coded console output (chalk)

---

## ⚙️ Installation & Setup

### Prerequisites
- Node.js 14+ 
- MongoDB (local or Atlas)
- npm package manager

### Steps
```bash
# 1. Install server dependencies
npm install

# 2. Install client dependencies
npm run clientinstall

# 3. Configure MongoDB (update db.js if using Atlas)

# 4. Start in development mode
npm run dev-full

# Server: http://localhost:8000
# Client: http://localhost:3000
```

---

## 📊 Project Statistics

| Metric | Value |
|--------|-------|
| **Backend Dependencies** | 8 packages |
| **Frontend Dependencies** | 9 packages |
| **Dev Dependencies** | 1 package |
| **API Endpoints** | 5 routes |
| **Frontend Routes** | 5 pages |
| **Database Collections** | 2 models |
| **React Components** | 5 components |

---

## 🔍 Code Quality

**Testing**
- Jest testing framework integrated
- React Testing Library for component tests
- Test files: `App.test.js`, `setupTests.js`

**Styling**
- Individual CSS files per component
- Global CSS styling (`App.css`, `index.css`)
- Responsive design structure

---

## 📝 Notes & Recommendations

### Current Status
- ✅ Full CRUD operations for members implemented
- ✅ Image upload functionality working
- ✅ Responsive frontend with routing
- ✅ MongoDB integration complete

### Potential Enhancements
1. **Authentication** - Add user authentication and authorization
2. **Validation** - Implement frontend input validation
3. **Search/Filter** - Add member search and filtering capabilities
4. **Pagination** - Implement pagination for large member lists
5. **Testing** - Expand test coverage
6. **API Documentation** - Add Swagger/OpenAPI documentation
7. **Error Boundaries** - Add React error boundaries for better error handling
8. **Performance** - Implement caching strategies
9. **Logging** - Add comprehensive logging system
10. **Deployment** - Containerize with Docker for easy deployment

### Security Considerations
- ⚠️ Enable rate limiting
- ⚠️ Implement input sanitization
- ⚠️ Add request validation middleware
- ⚠️ Use environment variables for sensitive data
- ⚠️ Implement file upload restrictions (size, type)
- ⚠️ Add HTTPS in production

---

## 📌 Database Connection

**Current Configuration:**
```javascript
mongodb://localhost:27017/studentDB
```

**For MongoDB Atlas:**
Replace connection string in `db.js` with:
```
mongodb+srv://username:password@cluster.mongodb.net/studentDB?retryWrites=true&w=majority
```

---

## 📞 Support

For issues or improvements, refer to the following files:
- **Server Logic**: [server.js](server.js)
- **Database Setup**: [db.js](db.js)
- **Data Models**: [Member.js](Member.js), [Student.js](Student.js)
- **Frontend App**: [client/src/App.js](client/src/App.js)

---

**Report Generated**: April 24, 2026
**Project Version**: 1.0.0
