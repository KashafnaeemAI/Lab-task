class StatefulClassroomAgent:
    def __init__(self, initial_mode=None):
        # Remember the last target mode sent
        self.last_mode = initial_mode

    def decide_target_mode(self, temp, occupied):
        # Keep empty room priority and exact < / > thresholds
        if not occupied:
            return "ECO"
        if temp > 26:
            return "COOL"
        if temp < 20:
            return "WARM"
        return "IDLE"

    def step(self, temp, occupied):
        prev_mode = self.last_mode
        target_mode = self.decide_target_mode(temp, occupied)

        if target_mode == prev_mode:
            command_status = "NO_COMMAND (same target)"
        else:
            command_status = f"SEND_COMMAND: {target_mode}"
            self.last_mode = target_mode

        return {
            "prev_mode": prev_mode,
            "percept": (temp, occupied),
            "target_mode": target_mode,
            "command_outcome": command_status,
        }


def main():
    agent = StatefulClassroomAgent()
    test_percepts = [
        (29, True),   # COOL -> send command
        (29, True),   # COOL -> repeat percept, no duplicate command
        (28, True),   # COOL -> repeated mode, no duplicate command
        (26, True),   # exact boundary 26 -> IDLE
        (20, True),   # exact boundary 20 -> IDLE (same mode, no command)
        (19, True),   # WARM -> mode transition
        (29, False),  # empty room -> ECO (overrides high temp)
        (25, False),  # empty room -> ECO again (no duplicate command)
    ]

    for idx, p in enumerate(test_percepts, 1):
        res = agent.step(*p)
        print(
            f"#{idx} | prev={str(res['prev_mode']):<4} | percept={str(res['percept']):<11} "
            f"| target={res['target_mode']:<4} | {res['command_outcome']}"
        )


if __name__ == "__main__":
    main()