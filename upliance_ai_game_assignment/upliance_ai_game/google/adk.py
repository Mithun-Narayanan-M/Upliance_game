# Minimal local stub for Google ADK
# This mimics Agent and tool behavior for offline execution

def tool(func):
    """Decorator to mark a function as a tool."""
    func.is_tool = True
    return func


class Agent:
    def __init__(self, name: str, instructions: str = "", tools=None):
        self.name = name
        self.instructions = instructions
        self.tools = tools or []

    def __repr__(self):
        return f"Agent(name={self.name}, tools={len(self.tools)})"
