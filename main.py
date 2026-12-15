
from Engine.Graficos import SpriteClass
from Engine.Presentation import FrameBuffer, Renderer, Viewport, Compositor, Terminal

import shutil
import time

fundo = SpriteClass.Sprite([
    ['0',' ',' ',' ',' ','0',' ',' '],
    [' ',' ','0',' ',' ','0',' ',' '],
    ['0',' ',' ',' ',' ',' ',' ','0']
], 0, 0, 0)

personagem = SpriteClass.Sprite([
    [None, 'O', None],
    ['/', '|', '\\'],
    ['/', ' ', '\\'],
], 10, 2, 1)

efeito = SpriteClass.Sprite([
    ['´´´´']
], 20, 3, 1)

FPS = 30
FRAME_TIME = 1 / FPS

# Inicialização dos sistemas
renderizador = Renderer.Renderer()
framebuffer = FrameBuffer.FrameBuffer(10, 5)
terminal = Terminal.Terminal()

size = shutil.get_terminal_size()

viewport = Viewport.Viewport(
    0,
    0,
    max(1, size.columns - 1),
    size.lines
)

compositor = Compositor.Compositor(
    [fundo, personagem, efeito],
    framebuffer
)

try:
    terminal.inicializar()

    while True:
        frame_start = time.perf_counter()

        # Verificar dimensões físicas do terminal
        size = shutil.get_terminal_size()

        new_largura = max(1, size.columns - 1)
        new_altura = max(1, size.lines)

        # Atualizar viewport
        if (
            viewport.largura != new_largura
            or viewport.altura != new_altura
        ):
            viewport.largura = new_largura
            viewport.altura = new_altura

        # Composição
        compositor.main()

        # Renderização
        renderizador.render(framebuffer, viewport)

        # Controle de FPS
        elapsed = time.perf_counter() - frame_start
        remaining = FRAME_TIME - elapsed

        if remaining > 0:
            time.sleep(remaining)

except KeyboardInterrupt:
    pass

except Exception as e:
    print(f"Erro durante a execução: {e}")

finally:
    terminal.encerrar()
