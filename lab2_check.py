from lab2_model import StatefulClassroomAgent


def run_checks():
    agent = StatefulClassroomAgent()

    # 1. Exact boundaries (20 and 26 when occupied=True should be IDLE)
    r1 = agent.step(20, True)
    assert r1["target_mode"] == "IDLE", f"Expected IDLE at 20, got {r1['target_mode']}"

    r2 = agent.step(26, True)
    assert r2["target_mode"] == "IDLE" and r2["command_outcome"].startswith("NO_COMMAND")

    # 2. Mode transition to COOL, then repeated percepts
    r3 = agent.step(27, True)
    assert r3["target_mode"] == "COOL" and r3["command_outcome"].startswith("SEND_COMMAND")

    r4 = agent.step(27, True)
    assert r4["target_mode"] == "COOL" and r4["command_outcome"].startswith("NO_COMMAND")

    # 3. Empty room priority over high temperature
    r5 = agent.step(35, False)
    assert r5["target_mode"] == "ECO" and r5["command_outcome"].startswith("SEND_COMMAND")

    print("All basic checks passed successfully.")


if __name__ == "__main__":
    run_checks()