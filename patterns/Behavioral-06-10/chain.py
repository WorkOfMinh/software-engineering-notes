class Handler:
    def __init__(self, accepts, answer, successor=None):
        self.accepts = accepts
        self.answer = answer
        self.successor = successor

    def handle(self, request):
        if self.accepts(request):
            return self.answer
        if self.successor is not None:
            return self.successor.handle(request)
        return "Manual"


def refunds():
    manager = Handler(lambda amount: 0 < amount <= 500, "Manager")
    return Handler(lambda amount: 0 < amount <= 50, "Clerk", manager)


# Advanced
def ticket_chain():
    tech = Handler(lambda s: "wifi" in s.casefold(), "IT")
    urgent = Handler(lambda s: "urgent" in s.casefold(), "Duty", tech)
    return Handler(lambda s: not s.strip(), "Invalid", urgent)
