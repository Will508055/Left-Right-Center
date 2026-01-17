class CircularList:
    def __init__(self, data=[]):
        self.data = data
        self.index = 0

    def current(self):
        return self.data[self.index]

    def next(self):
        next_index = (self.index + 1) % len(self.data)
        return self.data[next_index]
    
    def previous(self):
        previous_index = (self.index - 1) % len(self.data)
        return self.data[previous_index]
    
    def advance(self):
        self.index = (self.index + 1) % len(self.data)
        return None