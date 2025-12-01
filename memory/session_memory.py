class SessionMemory:
    def __init__(self):
        self.sessions = {}

    def get_state(self, s):
        if s not in self.sessions:
            self.sessions[s] = {
                "history": [],
                "common_routes": [],
                "typical_travel_times": [],
                "trusted_contacts": []
            }
        return self.sessions[s]

    def update_history(self, s, role, content):
        self.get_state(s)["history"].append({"role": role, "content": content})
