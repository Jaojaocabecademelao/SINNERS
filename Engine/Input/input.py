import asyncio as io
import keyboard as kb
import time as t

class KeyboardInput:
    def __init__(self) -> None:
        self.inputbuffer = dict() # Recebe as entradas das entidades no jogo, cada chave é uma 
                                  # entidade e o valor, uma lista de listas, com cada lista 
                                  # contendo a estrutura (tecla, tempo em milissegundos)

    def rodar(self):
        io.run(self.gravar_buffer())

    
    async def gravar_buffer(self):
        w_pos = None
        a_pos = None
        s_pos = None
        d_pos = None
        q_pos = None
        f_pos = None
        g_pos = None

        key_num = 0
        while True:
            if kb.is_pressed('w') and w_pos == None:
                self.inputbuffer[f'{key_num}'] =  ['w', 0.01]
                w_pos = len(self.inputbuffer) - 1
            elif kb.is_pressed('w') and w_pos != None:
                self.inputbuffer[w_pos][1] += 1
            else:
                s_pos = None

            if kb.is_pressed('a'):
                self.inputbuffer[f'{key_num}'] =  ['a', 0.01]
                a_pos = len(self.inputbuffer) - 1

            elif kb.is_pressed('a') and a_pos != None:
                self.inputbuffer[a_pos][1] += 1

            else:
                a_pos = None


            if kb.is_pressed('s'):
                self.inputbuffer[f'{key_num}'] =  ['s', 0.01]
                s_pos = len(self.inputbuffer) - 1

            elif kb.is_pressed('s') and s_pos != None:
                self.inputbuffer[s_pos][1] += 1

            else:
                s_pos = None


            if kb.is_pressed('d'):
                self.inputbuffer[f'{key_num}'] =  ['d', 0.01]
                d_pos = len(self.inputbuffer) - 1

            elif kb.is_pressed('d') and d_pos != None:
                self.inputbuffer[d_pos][1] += 1

            else:
                d_pos = None


            if kb.is_pressed('q'):
                self.inputbuffer[f'{key_num}'] =  ['q', 0.01]
                q_pos = len(self.inputbuffer) - 1

            elif kb.is_pressed('q') and q_pos != None:
                self.inputbuffer[q_pos][1] += 1

            else:
                q_pos = None


            if kb.is_pressed('f'):
                self.inputbuffer[f'{key_num}'] =  ['f', 0.01]
                f_pos = len(self.inputbuffer) - 1

            elif kb.is_pressed('f') and f_pos != None:
                self.inputbuffer[f_pos][1] += 1

            else:
                f_pos = None


            if kb.is_pressed('g'):
                self.inputbuffer[f'{key_num}'] =  ['g', 0.01]
                g_pos = len(self.inputbuffer) - 1

            elif kb.is_pressed('g') and g_pos != None:
                self.inputbuffer[g_pos][1] += 1

            else:
                g_pos = None

            key_num += 1 