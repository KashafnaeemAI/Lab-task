class ClassroomAgent:
    def act(self, temp, occupied):
        if not occupied:
            return "ECO"
        if temp > 26:
            return "COOL"
        if temp < 20:
            return "WARM"
        return "IDLE"


def main():
    agent = ClassroomAgent()
    percepts = [
        (29, True),
        (29, True),
        (20, True),
        (26, True),
        (19, True),
        (29, False),
    ]

    print("Step | Percept          | Target Mode")
    print("-" * 42)
    for step, percept in enumerate(percepts, 1):
        mode = agent.act(*percept)
        print(f"{step:<4} | {str(percept):<16} | {mode}")

if __name__ == "__main__":
    main()