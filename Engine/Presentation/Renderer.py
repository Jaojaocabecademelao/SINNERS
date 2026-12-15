
class Renderer:
    def render(self, framebuffer, viewport):
        output = "\033[H"

        for y in range(framebuffer.altura):
            linha = []

            for x in range(framebuffer.largura):
                world_x = viewport.x + x
                world_y = viewport.y + y

                if (
                    0 <= world_x < framebuffer.largura
                    and 0 <= world_y < framebuffer.altura
                ):
                    char = framebuffer.buffer[world_y][world_x]
                else:
                    char = " "

                linha.append(char)

            output += "".join(linha)

            if y < framebuffer.altura - 1:
                output += "\n"

        print(output, end="", flush=True)
