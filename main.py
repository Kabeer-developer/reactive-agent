# Reactive Agent Example

class ReactiveAgent:
    def __init__(self):
        self.direction = "NORTH"  # Initial direction

    def act(self, command):
        if command == "move":
            return "Robot moves forward"
        elif command == "turn left":
            return "Robot turns left"
        elif command == "turn right":
            return "Robot turns right"
        else:
            return "Unknown command"


# --- Test the agent ---
agent = ReactiveAgent()

commands = ["move", "turn left", "move", "turn right", "jump"]

for cmd in commands:
    print(f"Command: {cmd} → Action: {agent.act(cmd)}")
