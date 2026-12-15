class FrameBuffer:
    def __init__(self, largura: int, altura: int):
        self.largura = largura
        self.altura = altura
        # O valor foi colocado como sendo ' ' para testes, troque para '#' quando finalizar
        self.buffer = [[' ' for _ in range(self.largura)] for _ in range(self.altura)]
        
    def desenhar(self, x, y, char):
        if (x >= 0 and x < self.largura) and (y >= 0 and y < self.altura) and char is not None:
            self.buffer[y][x] = char
        elif char is None and (x >= 0 and x < self.largura) and (y >= 0 and y < self.altura):
            pass
        else:
            raise IndexError(f"{x} ou {y} não é um índice presente no buffer.")

    def limpar_buffer(self):
        for y in range(self.altura):
            for x in range(self.largura):
                self.buffer[y][x] = " "

    def ler(self, x, y):
        if (x >= 0 and x < self.largura) and (y >= 0 and y < self.altura):
            return self.buffer[y][x]
        else:
            raise IndexError(f"{x} ou {y} não é um índice presente no buffer.")