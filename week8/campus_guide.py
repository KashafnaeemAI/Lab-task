# AI Lab 8 - Student Campus Guide

# Dictionary of campus services, keywords and responses
services = {
    "Library": {
        "keywords": ["library", "books", "book", "reading"],
        "response": "You can visit the library for books and reading."
    },
    "Registration Office": {
        "keywords": ["registration", "admission", "register", "enrollment"],
        "response": "Visit the Registration Office for admission or registration help."
    },
    "Computer Lab": {
        "keywords": ["computer", "lab", "practical"],
        "response": "You can use the Computer Lab for practical work."
    },
    "Cafeteria": {
        "keywords": ["cafeteria", "food", "lunch", "canteen"],
        "response": "Visit the Cafeteria for food and refreshments."
    }
}

# Campus map (graph)
campus = {
    "Helpdesk": ["Main Hall"],
    "Main Hall": ["Helpdesk", "Library", "Registration Office", "Computer Lab"],
    "Library": ["Main Hall", "Cafeteria"],
    "Registration Office": ["Main Hall"],
    "Computer Lab": ["Main Hall", "Cafeteria"],
    "Cafeteria": ["Library", "Computer Lab"]
}

# Clean and tokenize the student's question
def clean_text(question):
    question = question.lower()

    for mark in [".", ",", "?", "!"]:
        question = question.replace(mark, "")

    words = question.split()
    return words


# Find the service using keywords
def find_service(words):
    for service in services:
        keywords = services[service]["keywords"]

        for word in words:
            if word in keywords:
                return service

    return None


# BFS finds the shortest route from Helpdesk
def bfs(start, goal):
    queue = [[start]]
    visited = []

    while queue:
        path = queue.pop(0)
        current = path[-1]

        if current == goal:
            return path

        if current not in visited:
            visited.append(current)

            for neighbour in campus[current]:
                if neighbour not in visited:
                    new_path = path + [neighbour]
                    queue.append(new_path)

    return None


# Main program
print("STUDENT CAMPUS GUIDE")
print("Available services: Library, Registration Office, Computer Lab, Cafeteria")

query = input("\nEnter your question: ")

words = clean_text(query)
service = find_service(words)

if service is None:
    print("\nSorry! I could not understand your question.")
    print("Please ask about the library, registration, computer lab or cafeteria.")

else:
    response = services[service]["response"]
    route = bfs("Helpdesk", service)

    print("\nService Found:", service)
    print("Response:", response)

    if route:
        print("Route:", " -> ".join(route))
    else:
        print("No route found.")

print("\nThank you for using Student Campus Guide!")