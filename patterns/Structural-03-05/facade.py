class HomeCinema:
    def __init__(self, light, screen):
        self.light = light
        self.screen = screen

    def watch(self, movie):
        self.light.dim()
        self.screen.play(movie)


# Advanced: coordinate three services, each provided by the caller.
class HelpDesk:
    def __init__(self, classifier, store, notifier):
        self.classifier = classifier
        self.store = store
        self.notifier = notifier

    def submit(self, title):
        title = title.strip()
        if not title:
            raise ValueError("Missing title")
        team = self.classifier.route(title)
        key = self.store.save(title, team)
        try:
            self.notifier.send(key, team)
        except TimeoutError:
            return key, "saved_notification_unknown"
        return key, "notified"
