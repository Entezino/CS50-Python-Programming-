# UniPortal – A Python-Based University Information System
#### Video Demo: <URL HERE>
#### Description:

UniPortal is a command-line university information system built in Python for my CS50 final project. It simulates a simplified academic portal used by students and professors to manage courses, enrollments, grades, and academic information. The project demonstrates object-oriented programming, file handling, exceptions, data persistence, and regular expressions (regex), all implemented in a clean, modular, and scalable structure.

The system supports two primary types of users: students and professors. Each user type has its own login, menu system, and actions they can perform. Data is fully persisted in a local JSON file, allowing users, courses, and grades to be stored across program sessions. The program emphasizes good software design practices, such as separating responsibilities into distinct classes, validating input rigorously, and handling errors gracefully with custom exception types.

## Project Structure

This project is implemented in a single Python file (project.py) for simplicity, but it uses clear class-based architecture so it could easily be split into modules in the future. The main components are:

### 1. Entities (Models)
- **User**: Base class for shared attributes such as `user_id`, `name`, `email`, and `password`.
- **Student**: Extends User with `major`, `year`, `enrolled_courses`, and `grades`.
- **Professor**: Extends User with `department` and `courses_teaching`.
- **Course**: Represents a university course including schedule, capacity, professor assignment, etc.

### 2. UniversitySystem Class (Core Logic)
The central class that manages:
- Registration and authentication  
- Course creation  
- Enrollment and dropping  
- Grade assignment  
- Loading/saving JSON data  

### 3. Menu Functions
Text-based menus for:
- Main Menu  
- Student Menu  
- Professor Menu  

## Design Choices and Rationale

### Why OOP?
Object-oriented programming provides clean modeling of Students, Professors, and Courses, improving maintainability and scalability.

### Why JSON?
JSON is human-readable and perfect for simple, persistent storage without needing a database.

### Why Regex?
Used to validate:
- `.edu` emails  
- Password complexity  
- Course code format (e.g., CS101)  
- User IDs (`S####` / `P####`)  

### Why Custom Exceptions?
Custom exceptions keep menus clean and provide detailed, user-friendly error messages.

## Features Implemented
- Registration & login (students/professors)  
- Persistent storage in `data.json`  
- Course creation (professors)  
- Student enrollment/drop  
- Grade assignment (professors)  
- View grades (students)  
- Input validation with regex  
- Clean OOP design  
- Full error handling  

## Final Thoughts

This project reflects a realistic model of a university portal while staying within CS50's constraints. It features strong structure, extensibility, and robust logic flow. Features like GPA calculation, schedule conflict detection, transcripts, admin roles, or editing courses could easily be added in the future.

This project represents the culmination of my CS50 journey and demonstrates the skills I gained throughout the course.
