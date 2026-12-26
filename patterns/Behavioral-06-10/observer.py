class Bulletin:
    def __init__(self):
        self.listeners = []

    def subscribe(self, listener):
        if listener not in self.listeners:
            self.listeners.append(listener)

    def unsubscribe(self, listener):
        self.listeners.remove(listener)

    def publish(self, event):
        for listener in tuple(self.listeners):
            listener(event)


# Advanced: isolate failures and report them to the caller.
class TicketFeed(Bulletin):
    def publish(self, event):
        failures = []
        for listener in tuple(self.listeners):
            try:
                listener(event)
            except Exception as exc:
                failures.append((listener, exc))
        return failures
