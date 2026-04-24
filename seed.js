const mongoose = require('mongoose');
const connectDB = require('./db');
const Member = require('./Member');

// Connect to database
connectDB();

const sampleMembers = [
  {
    name: 'Sarah Johnson',
    role: 'Team Lead',
    email: 'sarah.johnson@company.com',
    contact: '+1-555-0123',
  },
  {
    name: 'Michael Chen',
    role: 'Senior Developer',
    email: 'michael.chen@company.com',
    contact: '+1-555-0124',
  },
  {
    name: 'Emily Rodriguez',
    role: 'UI/UX Designer',
    email: 'emily.rodriguez@company.com',
    contact: '+1-555-0125',
  },
  {
    name: 'David Kim',
    role: 'Backend Developer',
    email: 'david.kim@company.com',
    contact: '+1-555-0126',
  },
  {
    name: 'Lisa Thompson',
    role: 'Project Manager',
    email: 'lisa.thompson@company.com',
    contact: '+1-555-0127',
  },
  {
    name: 'James Wilson',
    role: 'DevOps Engineer',
    email: 'james.wilson@company.com',
    contact: '+1-555-0128',
  },
  {
    name: 'Anna Martinez',
    role: 'Frontend Developer',
    email: 'anna.martinez@company.com',
    contact: '+1-555-0129',
  },
  {
    name: 'Robert Taylor',
    role: 'QA Engineer',
    email: 'robert.taylor@company.com',
    contact: '+1-555-0130',
  }
];

async function seedDatabase() {
  try {
    // Clear existing data
    await Member.deleteMany({});
    console.log('Cleared existing members');

    // Add sample members
    for (const memberData of sampleMembers) {
      const member = new Member(memberData);
      await member.save();
      console.log(`Added member: ${member.name}`);
    }

    console.log('Database seeded successfully!');
    process.exit(0);
  } catch (error) {
    console.error('Error seeding database:', error);
    process.exit(1);
  }
}

seedDatabase();