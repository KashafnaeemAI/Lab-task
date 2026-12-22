# Campus Helpdesk Assistant
# Lab 7 - Revision of Labs 1-6

from collections import deque
import re


# Campus support locations and their connections
campus_graph = {
    "Helpdesk": ["Admin Office", "IT Support"],
    "Admin Office": ["Helpdesk", "Registration", "Accounts"],
    "Registration": ["Admin Office", "Examination"],
    "Accounts": ["Admin Office", "Examination"],
    "Examination": ["Registration", "Accounts", "Library"],
    "IT Support": ["Helpdesk", "Library"],
    "Library": ["IT Support", "Examination"]
}


# Clean the student's query and split it into words
def clean_query(query):
    query = query.lower()
    query = re.sub(r"[^a-z0-9\s]", " ", query)
    words = query.split()
    return words


# Find the topic by using simple keyword rules
def find_topic(words):
    query_text = " ".join(words)

    if "registration" in query_text or "enroll" in query_text or "admission" in query_text:
        return "Registration"

    elif "fee" in query_text or "payment" in query_text or "account" in query_text:
        return "Accounts"

    elif "exam" in query_text or "result" in query_text or "paper" in query_text:
        return "Examination"

    elif "computer" in query_text or "internet" in query_text or "wifi" in query_text or "password" in query_text:
        return "IT Support"

    elif "book" in query_text or "library" in query_text:
        return "Library"

    else:
        return None


# BFS finds the shortest path in the campus graph
def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = [start]

    while queue:
        path = queue.popleft()
        current_location = path[-1]

        if current_location == goal:
            return path

        for neighbour in graph[current_location]:
            if neighbour not in visited:
                visited.append(neighbour)
                new_path = path + [neighbour]
                queue.append(new_path)

    return None


# Give a short response for the selected department
def get_response(topic):
    responses = {
        "Registration": "Visit the Registration Office for course registration and enrollment help.",
        "Accounts": "Visit the Accounts Office for fee and payment questions.",
        "Examination": "Visit the Examination Office for exam and result information.",
        "IT Support": "Visit IT Support for computer, internet, Wi-Fi or password problems.",
        "Library": "Visit the Library for books and library-related help."
    }

    return responses[topic]


# Main program
def main():
    print("=" * 50)
    print("       CAMPUS HELPDESK ASSISTANT")
    print("=" * 50)
    print("Ask a question about registration, fees, exams, IT or library.")
    print("Type 'exit' to close the program.")

    while True:
        query = input("\nEnter your question: ")

        if query.lower().strip() == "exit":
            print("Thank you for using Campus Helpdesk Assistant.")
            break

        words = clean_query(query)
        topic = find_topic(words)

        if topic is None:
            print("Sorry, I could not understand your question.")
            print("Please ask about registration, fees, exams, IT support or library.")
            continue

        route = bfs(campus_graph, "Helpdesk", topic)

        if route:
            print("\nTopic:", topic)
            print("Route:", " -> ".join(route))
            print("Guidance:", get_response(topic))
        else:
            print("Sorry, no route was found for this service.")


if __name__ == "__main__":
    main()