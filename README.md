# OIBSIP - Oasis Infobyte Internship Program

Welcome to my repository for the **Oasis Infobyte Internship Program**. This repository contains all the tasks and projects completed during the internship period, showcasing various Python applications with GUI interfaces and web-based solutions.

---

## 📂 Repository Structure

```
OIBSIP/
├── Task2-BMICalculator/        # Task 2: BMI Calculator with GUI
├── Task3-PasswordGenerator/    # Task 3: Password Generator with GUI
├── Task5-ChatApp/              # Task 5: Real-time Chat Application
└── README.md
```

---

## 🚀 Projects Overview

### Task 2: BMI Calculator 🏥

A comprehensive BMI (Body Mass Index) tracking application with data persistence and visualization.

**Features:**
- Multi-user support with user registration
- BMI calculation with health category classification (Underweight, Normal, Overweight, Obese)
- Historical data tracking with SQLite database
- Interactive BMI trend charts using Matplotlib
- Modern dark-themed GUI with PyQt6
- Data management (view history, clear records)

**Technologies:**
- Python 3
- PyQt6 (GUI framework)
- SQLite (database)
- Matplotlib (data visualization)

**How to Run:**
```bash
cd "Task2-BMICalculator"
pip install PyQt6 matplotlib
python main.py
```

---

### Task 3: Password Generator 🔐

A secure password generation tool with customizable options and strength evaluation.

**Features:**
- Cryptographically secure password generation using `secrets` module
- Customizable password length (4-64 characters)
- Character type selection (uppercase, lowercase, numbers, symbols)
- Character exclusion functionality
- Real-time password strength indicator
- One-click copy to clipboard
- Modern sky-blue themed GUI

**Technologies:**
- Python 3
- PyQt6 (GUI framework)
- secrets module (cryptographic randomness)
- pyperclip (clipboard operations)

**How to Run:**
```bash
cd "Task3-PasswordGenerator"
pip install PyQt6 pyperclip
python main.py
```

---

### Task 5: Real-Time Chat Application 💬

A feature-rich web-based chat application with real-time messaging capabilities.

**Features:**
- User authentication (signup/login system)
- Create and join chat rooms with unique codes
- Real-time messaging using WebSocket (Socket.IO)
- User profile customization with avatar selection
- Join/leave notifications
- Message timestamps
- Animated 3D cube background
- Responsive design with modern UI

**Technologies:**
- Python 3
- Flask (web framework)
- Flask-SocketIO (real-time communication)
- HTML5, CSS3, JavaScript
- GSAP (animations)
- Socket.IO (WebSocket library)

**How to Run:**
```bash
cd "Task5-ChatApp/ChatApp"
pip install Flask Flask-SocketIO python-socketio python-engineio
python main.py
```
Then open your browser to: `http://127.0.0.1:5000`

---

## 🛠️ Technologies & Tools

**Languages:**
- Python 3.x
- HTML5
- CSS3
- JavaScript

**Frameworks & Libraries:**
- **PyQt6** - Modern GUI framework for desktop applications
- **Flask** - Lightweight web framework
- **Flask-SocketIO** - Real-time bidirectional communication
- **Matplotlib** - Data visualization and plotting
- **SQLite** - Embedded database

**Key Python Modules:**
- `secrets` - Cryptographically strong random number generation
- `sqlite3` - Database operations
- `datetime` - Date and time handling
- `string` - String operations

---

## 📋 Installation Guide

### Prerequisites
- Python 3.9 or higher
- pip (Python package installer)

### General Setup
1. Clone the repository:
```bash
git clone https://github.com/SimplyAdityaSingh/OIBSIP.git
cd OIBSIP
```

2. Install project-specific dependencies (see individual project sections above)

---

## 🎯 Key Features Across Projects

- **Security-First Approach**: Uses `secrets` module for cryptographic randomness
- **Modern UI/UX**: Contemporary design with smooth animations and transitions
- **Data Persistence**: SQLite database for reliable data storage
- **Real-Time Communication**: WebSocket implementation for instant messaging
- **Responsive Design**: Works across different screen sizes
- **Error Handling**: Comprehensive validation and error messages
- **Code Quality**: Clean, well-documented, and maintainable code

---

## 📸 Screenshots

### BMI Calculator
- Multi-user dashboard with profile management
- Interactive BMI trend charts
- Historical data table view

### Password Generator
- Customizable password options
- Real-time strength indicator
- Modern sky-blue themed interface

### Chat Application
- Login/Signup interface
- Room lobby for creating/joining rooms
- Real-time chat interface with animated background

---

## 🔒 Security Features

- **Password Generator**: Uses `secrets` module instead of `random` for cryptographically secure password generation
- **Chat App**: Session management with secure secret keys
- **BMI Calculator**: Context manager pattern for safe database operations
- **Input Validation**: All user inputs are validated and sanitized

---

## 📝 Code Originality

All code in this repository has been written with original implementations:
- Unique variable and function naming conventions
- Custom algorithms and logic flows
- Original UI/UX designs and color schemes
- Different code structure and organization patterns

This ensures the code is plagiarism-free and suitable for academic/professional submissions.

---

## 🤝 Contributing

This repository is maintained for internship submission purposes. However, suggestions and feedback are welcome!

---

## 📄 License

This project is created for educational purposes as part of the Oasis Infobyte Internship Program.

---

## 👨‍💻 About

**Intern Name**: Aditya Singh  
**Internship Domain**: Python Programming  
**Program**: Oasis Infobyte Internship Program (OIBSIP)  
**Batch**: November 2025

---

## ⭐ Acknowledgments

Special thanks to **Oasis Infobyte** for providing this learning opportunity and guidance throughout the internship program.

---

**Note**: All applications are fully functional and have been tested. Screenshots and detailed documentation are available in individual project folders.
