# Support Platform for Organizing Course Activities

Bachelor’s Thesis Project – 2025  
Politehnica University of Bucharest  

## Overview
This project presents a web-based platform designed to improve the process of organizing and assigning activities within a university course.

The platform enables:
- Professors to create and manage activities
- Students to submit their preferences
- Automatic allocation of students to activities using an optimization algorithm

The system replaces inefficient manual solutions (e.g., Google Sheets), eliminating issues such as data overwriting, system crashes, and unfair allocation.

---

## Features

### Student
- Submit preferences for activities
- Select learning objectives (statements)
- View assigned activities
- Receive email notifications

### Professor / Admin
- Create, update, and manage activities
- Manage students and preferences
- Run allocation algorithm
- Send reminders to students

### System
- Preference-based activity allocation
- Role-based access control
- Email notification service
- Scalable architecture (~200 concurrent users)

---

## Allocation Algorithm

The core of the system is a **preference-based allocation algorithm** that:

- Assigns students to activities based on:
  - Activity preferences
  - Learning objectives (statements)
  - System constraints (capacity, availability)
- Maximizes fairness and satisfaction
- Ensures all students receive enough activities for maximum score

Inspired by optimization techniques such as:
- Hill Climbing
- Constraint Satisfaction approaches

---

## Architecture

The application follows a **client-server architecture**:


- Frontend: User interface for students and professors
- Backend: Business logic, authentication, allocation algorithm
- Database: Stores users, activities, preferences

---

## Technologies


- Frontend:  Angular
- Backend: Python, FastAPI
- Database: PostgreSQL
- Other: REST APIs, Email Service

---

## Motivation

The project was based on real student feedback:

- System crashes in Google Sheets  
- Data overwriting between users  
- Unfair "first come, first served" allocation  
- Students unable to complete required activities  

This platform solves these issues through automation and optimization.

---

## Results

- Improved fairness in activity allocation  
- Eliminated data conflicts and overwriting  
- Increased usability and user satisfaction  
- Supports up to ~200 concurrent users  

---

## Future Improvements

- Calendar integration (Google Calendar)
- Activity swapping between students
- Real-time notifications
- Advanced optimization algorithms

---



## Author

**Alina-Diana Pintoiu**  
Bachelor’s Degree in Computer Science  
Politehnica University of Bucharest  

---

## License

This project is for academic purposes.
