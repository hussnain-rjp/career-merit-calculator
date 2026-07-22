# Career Test & Merit Calculator

A Python command-line interface (CLI) application featuring user authentication, career aptitude testing, merit calculation, and report generation.

## Features

- **User Authentication**: Securely register (signup) and login to access your personal profile.
- **Career Aptitude Testing**: Short, tailored questionnaire designed to suggest matching career paths for:
  - Engineering & Computing (e.g., Computer Science, Software Engineering, Bioinformatics, Tech Support, etc.)
  - Medical field (e.g., MBBS, Pathology, Dentists, Physiotherapy, etc.)
- **Merit Calculator**: Calculators for admission merit score calculation based on specific criteria:
  - **Medical Field**: Formula: 50% Intermediate + 50% MDCAT
  - **Engineering Field**: Formula: 10% Matric + 25% Intermediate + 65% ECAT
- **Report Generation**: Automatically saves and displays historical test results and merit evaluation scores for each user.
- **Feedback System**: Allows users to leave feedback to help improve the application.

## Repository Structure

The project has been organized with clean separation of code and user data:

```plaintext
PROJECTS/
├── data/
│   ├── feedback.txt
│   ├── users.txt
│   └── *_merit.txt / *_results.txt (Individual user data)
├── .gitignore
├── README.md
└── pf.py
```

## Getting Started

### Prerequisites
- Python 3.x installed on your system.

### How to Run

1. Open your terminal or command prompt in the root of the project directory.
2. Run the main script:
   ```bash
   python pf.py
   ```
3. Follow the CLI prompt instructions.
