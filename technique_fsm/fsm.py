# technique_fsm/fsm.py
# Simple reusable FSM implementation (State base + FSM controller)

class State:
    def enter(self, entity): ...
    def execute(self, entity): ...
    def exit(self, entity): ...

class FSM:
    def __init__(self, owner):
        self.owner = owner
        self.current = None
        self.previous = None

    def change_state(self, new_state):
        if self.current is not None:
            try:
                self.current.exit(self.owner)
            except Exception:
                pass
        self.previous = self.current
        self.current = new_state
        if self.current is not None:
            self.current.enter(self.owner)

    def update(self):
        if self.current is not None:
            self.current.execute(self.owner)

    def revert(self):
        if self.previous is not None:
            self.change_state(self.previous)
