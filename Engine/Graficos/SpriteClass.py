class Sprite:
    def __init__(self, pixels, camada, x, y):
        self.pixels = pixels
        self.camada = camada
        self.x = x
        self.y = y
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.pixels):
            self.index += 1
        else:
            self.index = 0
            raise StopIteration
        return self.pixels[self.index - 1]
