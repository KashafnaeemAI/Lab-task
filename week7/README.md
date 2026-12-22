Campus Helpdesk Assistant
Introduction
This is a small Python project made for AI Lab 7. It works like a simple campus helpdesk. A student can enter a question and the program tries to find the related university department.
Features
Cleans the student's question and changes it into words.
Uses simple keyword rules to find the topic.
Stores campus locations in a graph.
Uses Breadth First Search (BFS) to find a route.
Prints a short guidance message.
Shows a safe message when the question is not recognized.
Support Topics
Registration
Accounts and fee payment
Examination and results
IT Support
Library
Requirements
Python 3
No extra Python library is required. The program uses built-in modules.
How to Run
Open the project folder in VS Code.
Open the terminal.
Run this command:
python campus_helpdesk.py
Type a question and press Enter.
Type exit when you want to close the program.
Example Questions
Where can I get help with registration?
I have a fee payment problem.
Where can I check my exam result?
My Wi-Fi is not working.
I need a library book.
An unknown question can also be entered to check the fallback message.
AI Concepts Used
Rule-based system: keyword rules select a support topic.
Intelligent agent: the program receives a query and gives a response.
PEAS: the agent's task is described in the report.
Graph search: campus locations are connected in a graph.
BFS: finds a path from Helpdesk to the selected department.
Basic NLP: text cleaning and tokenization are used.
Note
This program gives basic guidance only. It is not an official university helpdesk and its answers should be confirmed from the relevant university office.