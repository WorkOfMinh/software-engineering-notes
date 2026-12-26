class Off:
    def press(self, lamp):
        lamp.state = On()


class On:
    def press(self, lamp):
        lamp.state = Off()


class Lamp:
    def __init__(self):
        self.state = Off()

    def press(self):
        self.state.press(self)


# Advanced
class Phase:
    def assign(self, ticket):
        raise ValueError("cannot assign")

    def close(self, ticket):
        raise ValueError("cannot close")

    def reopen(self, ticket):
        raise ValueError("cannot reopen")


class Open(Phase):
    def assign(self, ticket):
        ticket.phase = Assigned()


class Assigned(Phase):
    def close(self, ticket):
        ticket.phase = Closed()


class Closed(Phase):
    def reopen(self, ticket):
        ticket.phase = Open()


class Ticket:
    def __init__(self):
        self.phase = Open()

    def assign(self):
        self.phase.assign(self)

    def close(self):
        self.phase.close(self)

    def reopen(self):
        self.phase.reopen(self)
