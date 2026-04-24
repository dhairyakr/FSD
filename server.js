const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
const multer = require('multer');
const path = require('path');
const connectDB = require('./db');
const Member = require('./Member');

const app = express();
const PORT = process.env.PORT || 8000;

// Connect to MongoDB
connectDB();

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Serve uploaded images
app.use('/uploads', express.static(path.join(__dirname, 'uploads')));

// Create uploads directory if it doesn't exist
const fs = require('fs');
if (!fs.existsSync('uploads')) {
  fs.mkdirSync('uploads');
}

// Multer configuration for file uploads
const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    cb(null, 'uploads/');
  },
  filename: (req, file, cb) => {
    cb(null, Date.now() + path.extname(file.originalname));
  }
});

const upload = multer({ storage });

// Routes

// GET /api/members - Get all members
app.get('/api/members', async (req, res) => {
  try {
    const members = await Member.find();
    res.json(members);
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
});

// POST /api/members - Add new member
app.post('/api/members', upload.single('image'), async (req, res) => {
  try {
    const { name, role, email, contact } = req.body;
    
    // Validation
    if (!name || !role || !email || !contact) {
      return res.status(400).json({ message: 'All fields are required' });
    }

    const image = req.file ? req.file.filename : null;

    const member = new Member({
      name,
      role,
      email,
      contact,
      image
    });

    const savedMember = await member.save();
    res.status(201).json(savedMember);
  } catch (error) {
    console.error('Error adding member:', error);
    res.status(400).json({ message: error.message || 'Error adding member' });
  }
});

// GET /api/members/:id - Get single member
app.get('/api/members/:id', async (req, res) => {
  try {
    const member = await Member.findById(req.params.id);
    if (!member) {
      return res.status(404).json({ message: 'Member not found' });
    }
    res.json(member);
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
});

// PUT /api/members/:id - Update member
app.put('/api/members/:id', upload.single('image'), async (req, res) => {
  try {
    const { name, role, email, contact } = req.body;
    const updateData = { name, role, email, contact };
    
    if (req.file) {
      updateData.image = req.file.filename;
    }

    const member = await Member.findByIdAndUpdate(req.params.id, updateData, { new: true });
    if (!member) {
      return res.status(404).json({ message: 'Member not found' });
    }
    res.json(member);
  } catch (error) {
    res.status(400).json({ message: error.message });
  }
});

// DELETE /api/members/:id - Delete member
app.delete('/api/members/:id', async (req, res) => {
  try {
    const member = await Member.findByIdAndDelete(req.params.id);
    if (!member) {
      return res.status(404).json({ message: 'Member not found' });
    }
    res.json({ message: 'Member deleted successfully' });
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});