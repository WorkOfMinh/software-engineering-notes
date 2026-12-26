from typing import Protocol


class Renderer(Protocol):
    def render(self, text: str) -> str: ...


class Plain:
    def render(self, text):
        return text


class Wrapper:
    def __init__(self, inner: Renderer):
        self.inner = inner

    def render(self, text):
        return self.inner.render(text)


class Brackets(Wrapper):
    def render(self, text):
        return "[" + self.inner.render(text) + "]"


# Advanced: compare order of input transformations
class MaskDigits(Wrapper):
    def render(self, text):
        return self.inner.render("".join("*" if c.isdigit() else c for c in text))


class Numbered(Wrapper):
    def __init__(self, inner, number):
        super().__init__(inner)
        self.number = number

    def render(self, text):
        return self.inner.render(f"#{self.number} {text}")
