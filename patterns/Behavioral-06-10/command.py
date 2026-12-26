from dataclasses import dataclass


class Lamp:
    def __init__(self):
        self.on = False


@dataclass
class SwitchOn:
    lamp: Lamp

    def execute(self):
        self.lamp.on = True


def press(command):
    command.execute()


# Advanced: one local history, no concurrent edits.
@dataclass
class Ticket:
    owner: str


class Assign:
    def __init__(self, ticket, owner):
        self.ticket = ticket
        self.owner = owner
        self.done = False

    def execute(self):
        if self.done or not self.owner.strip():
            raise ValueError("invalid assignment")
        self.previous = self.ticket.owner
        self.ticket.owner = self.owner.strip()
        self.done = True

    def undo(self):
        if not self.done:
            raise ValueError("nothing to undo")
        self.ticket.owner = self.previous
        self.done = False


class History:
    def __init__(self):
        self.stack = []

    def run(self, command):
        command.execute()
        self.stack.append(command)

    def undo(self):
        if not self.stack:
            raise ValueError("empty history")
        self.stack[-1].undo()
        self.stack.pop()
