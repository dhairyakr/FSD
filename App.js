import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';
import Home from './components/Home';
import AddMember from './components/AddMember';
import ViewMembers from './components/ViewMembers';
import MemberDetails from './components/MemberDetails';
import EditMember from './components/EditMember';

function App() {
  return (
    <Router>
      <div className="App">
        <header className="App-header">
          <div className="header-content">
            <h1>👥 Student Team Management</h1>
            <p className="header-subtitle">Professional Team Collaboration Platform</p>
          </div>
        </header>
        <main>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/add-member" element={<AddMember />} />
            <Route path="/view-members" element={<ViewMembers />} />
            <Route path="/member/:id" element={<MemberDetails />} />
            <Route path="/edit-member/:id" element={<EditMember />} />
          </Routes>
        </main>
        <footer className="App-footer">
          <p>&copy; 2026 Student Team Management System. Built with ❤️</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
