### Expense Tracker
### Description:
This is my CS50x Final Project, a web-based expense tracker for tracking all my weekly expenses with a graph illustration. This web-based application, developed as my final project for Harvard's CS50x, is designed to help users gain better control over their finances. The tool allows for seamless logging of daily expenditures, which are then categorized and aggregated into a comprehensive weekly overview. To provide immediate visual feedback, the application features a dynamic graph illustration that tracks spending trends over time, helping users identify habits and stay within their budget.
In the modern world, financial literacy starts with awareness. Many people struggle to manage their finances not because they lack income, but because they lack a clear picture of their micro-spending habits. By narrowing the focus to a "weekly" view, this application provides a manageable timeframe for users to observe their behavior. If a user sees a significant spike in "Dining Out" on a Tuesday, they can adjust their behavior for the remainder of the week to stay on track. This project represents the culmination of my studies in CS50x, moving from the foundational logic of C and Python into a fully realized, data-driven web application that solves a real-world problem.
### About Me
Name: KHANDOKAR MUHAMMOD
From: Bogra, Bangladesh
GitHub Username: MD-1113
CS50 edX Username: K-Muhammod
Date Recorded: Thursday, 11-April-2026

I am a passionate aspiring developer from Bogra, Bangladesh. Completing CS50x has been a transformative journey that allowed me to transition from understanding basic algorithms to building complex, full-stack systems. This project is a reflection of my dedication to creating tools that are both functionally robust and visually intuitive.
Overview
This project is a simple web-based expense tracker that allows users to log, view, and manage their expenses. It features a dynamic chart to visualize expenses over time. At its core, the application acts as a bridge between a user's raw financial data and actionable insights. By leveraging a relational database, the system ensures that every dollar spent is accounted for, categorized, and ready for analysis.
The primary objective was to create a "frictionless" experience. Often, financial apps are too complex, leading users to stop using them after a few days. My Expense Tracker focuses on a clean UI and a fast entry system, ensuring that the process of logging an expense takes only a few seconds. This simplicity, combined with the power of visual analytics, makes it a potent tool for personal financial management.
### Features
Add New Expenses: Users can quickly input their spending data including the specific amount, a relevant category (such as Food, Transport, Utilities, or Entertainment), and the specific date of the transaction. This input is validated on the backend to ensure data integrity.
Tabular Data Format: All logged expenses are presented in a clean, organized table. This table is automatically sorted by date, allowing users to audit their spending history chronologically. It provides a granular look at the "who, what, and when" of their finances.
Interactive Visualizations: Using the power of Chart.js, the application transforms rows of data into a dynamic graph. This illustration provides a high-level overview of spending trends, making it easy to spot outliers or periods of high expenditure at a single glance.
Data Persistence: Unlike simple client-side tools, this application utilizes a robust SQLite backend. This means your data is safely stored on the server. Whether you refresh the page, close your browser, or return days later, your financial history remains intact and secure.
Responsive Design: The interface is built to be accessible across different devices, ensuring that users can log their expenses whether they are at their desk or on their mobile phone immediately after a purchase.
### Technologies Used
Frontend: HTML5, CSS3, and JavaScript. These form the skeletal structure and the interactive layer of the app. CSS was used to ensure a modern, professional aesthetic, while JavaScript handles the dynamic rendering of the charts.
Backend: Python (Flask). Flask serves as the "brain" of the application, handling the routing, processing user inputs, and managing the communication between the front-end interface and the back-end database.
Charting: Chart.js. This powerful JavaScript library was integrated to handle the data visualization aspects, turning JSON data from the Python backend into beautiful, interactive graphs.
Data Storage: SQLite. A lightweight but powerful relational database management system used to store user transactions and categories, ensuring that data retrieval is fast and reliable.
### Prerequisites
Before running this application, ensure you have the following installed on your local environment:
Python 3.x: The core programming language used for the backend logic.
Flask: The web framework (install via pip install Flask).
CS50 Library: (If applicable) or any specific Python packages listed in a requirements.txt file.
Modern Web Browser: (Chrome, Firefox, or Edge) to render the HTML/CSS and JavaScript components correctly.
### How to Run
Download or Clone: Obtain the project files by downloading the ZIP or cloning the repository from GitHub.
Open Terminal: Navigate to your project directory.
Navigate to Project Folder: Type cd project in your terminal to enter the specific directory containing the source code.
Initialize the Environment: (Optional but recommended) Create a virtual environment to manage your dependencies.
Run the Application: Type the following command in your terminal: python app.py.
Access the Web App: Once the server is running, open your browser and go to the local address provided (usually http://127.0.0.1:5000).
