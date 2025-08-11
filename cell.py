class cell:
    """A class representing a cell in the Game of Life."""
    
    def __init__(self, x, y, alive=False):
        self.x = x
        self.y = y
        self.alive = False
        self.next_state = None
        self.neighbors = []

        

    def __repr__(self):
        return f"Cell({self.x}, {self.y}, {'X' if self.alive else ' '})"
    
    def toString(self):
        return f"{'X' if self.alive else ' '}"