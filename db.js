const mongoose = require('mongoose');

// Connect to MongoDB
async function connectDB() {
  try {
    // Replace with your MongoDB Atlas connection string
    // Example: mongodb+srv://username:password@cluster.mongodb.net/studentDB?retryWrites=true&w=majority
    await mongoose.connect('mongodb://localhost:27017/studentDB');
    console.log('Connected to MongoDB');
  } catch (error) {
    console.error('MongoDB connection error:', error);
    console.log('Please ensure MongoDB is running or update the connection string for Atlas');
  }
}

module.exports = connectDB;