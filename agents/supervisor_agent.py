# supervisor_agent.py

class SupervisorAgent:

    def decide(self, user_input):

        user_input = user_input.lower()

        if "task" in user_input:
            return "task"

        elif any(word in user_input for word in [
            "teach",
            "explain",
            "what",
            "how",
            "why"
        ]):
            return "tutor"

        elif "memory" in user_input or "history" in user_input:
            return "memory"

        return "unknown"