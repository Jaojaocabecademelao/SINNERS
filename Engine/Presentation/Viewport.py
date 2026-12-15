import shutil

class Viewport:
    def __init__(self, x: int, y: int, largura: int, altura: int) -> None:
        self.x = x
        self.y = y
        self.largura = largura
        self.altura = altura
    
    def atualizar_dimensoes(self):
        size = shutil.get_terminal_size()
        self.width = size.columns - 1
        self.height = size.lines
    
    def move(self, x, y):
        self.x = x
        self.y = y