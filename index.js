const chalk = require('chalk');
const connectDB = require('./db');
const Student = require('./Student');

// Connect to database
connectDB();

// Simple in-memory student database (keeping for fallback)
let students = [];

// Function to add a student
async function addStudent(name, age, grade, email) {
  try {
    const student = new Student({
      name,
      age,
      grade,
      email,
    });
    await student.save();
    console.log(chalk.green(`Student added to MongoDB: ${student.name}`));
    return student;
  } catch (error) {
    console.error('Error adding student to MongoDB:', error.message);
    // Fallback to in-memory
    const memStudent = {
      id: students.length + 1,
      name,
      age,
      grade,
      email,
      createdAt: new Date().toISOString(),
    };
    students.push(memStudent);
    console.log(chalk.yellow(`Student added to memory: ${memStudent.name}`));
    return memStudent;
  }
}

// Function to display all students
async function displayStudents() {
  try {
    const dbStudents = await Student.find();
    console.log(chalk.blue('\n--- MongoDB Student Database ---'));
    if (dbStudents.length === 0) {
      console.log('No students in MongoDB');
    } else {
      dbStudents.forEach(student => {
        console.log(`ID: ${student._id}, Name: ${student.name}, Age: ${student.age}, Grade: ${student.grade}, Email: ${student.email}`);
      });
    }
  } catch (error) {
    console.log(chalk.red('Error fetching from MongoDB, showing memory data:'));
    console.log(chalk.blue('\n--- Memory Student Database ---'));
    if (students.length === 0) {
      console.log('No students in memory');
    } else {
      students.forEach(student => {
        console.log(`ID: ${student.id}, Name: ${student.name}, Age: ${student.age}, Grade: ${student.grade}, Email: ${student.email}`);
      });
    }
  }
  console.log('--- End Database ---\n');
}

// Add some sample students
async function initStudents() {
  await addStudent('John Doe', 20, 'A', 'john.doe@example.com');
  await addStudent('Jane Smith', 22, 'B+', 'jane.smith@example.com');
  await addStudent('Bob Johnson', 19, 'A-', 'bob.johnson@example.com');

  // Display all students
  await displayStudents();

  console.log(chalk.yellow('Student database is running successfully!'));
}

initStudents();