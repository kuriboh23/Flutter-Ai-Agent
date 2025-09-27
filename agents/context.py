# agents/context.py

class BoosterContext:
    def __init__(self):
        self.state = {
            "project_path": "",
            "last_read_file": "",
            "last_read_content": "",
            "last_observation": "",
            "execution_log": [],
        }

    def update(self, key, value):
        self.state[key] = value

    def get(self, key, default=None):
        return self.state.get(key, default)

    def __getitem__(self, key):
        return self.state.get(key, None)

    def __setitem__(self, key, value):
        self.state[key] = value

    def as_dict(self):
        return self.state