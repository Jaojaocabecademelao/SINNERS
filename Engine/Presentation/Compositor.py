class Compositor:
    def __init__(self, sprites, framebuffer):
        self.sprites = sprites
        self.framebuffer = framebuffer
    def main(self):
        self.framebuffer.limpar_buffer()
        self.percorrer_sprites()
        return None
    def ordenar_sprites(self):
        return sorted(self.sprites, key=lambda sprite: sprite.camada)
    def percorrer_sprites(self):
        sprites = self.ordenar_sprites()
        for sprite in sprites:
            for i, linha in enumerate(sprite.pixels):
                for j, pixel in enumerate(linha):
                    self.framebuffer.desenhar(sprite.x+j, sprite.y+i, pixel)
        return None