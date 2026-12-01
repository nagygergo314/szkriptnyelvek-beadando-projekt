class NG_Card:
    def __init__(self, value):
        self.value = value
        self.flipped = False
        self.matched = False

    def flip(self):
        self.flipped = True

    def hide(self):
        self.flipped = False

    def match(self):
        self.matched = True