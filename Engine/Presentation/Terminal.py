"""Classe de inicialização e configuração do terminal Windows."""

import ctypes
import ctypes.wintypes
import shutil
import config


class ResolutionError(Exception):
    def __init__(self, mensagem, codigo_de_erro):
        self.mensagem = mensagem
        self.codigo_de_erro = codigo_de_erro
        super().__init__(mensagem)

    def __str__(self):
        return f"{self.mensagem} (Código de Erro: {self.codigo_de_erro})"


class InitializationError(Exception):
    def __init__(self, mensagem, codigo_de_erro):
        self.mensagem = mensagem
        self.codigo_de_erro = codigo_de_erro
        super().__init__(mensagem)

    def __str__(self):
        return f"{self.mensagem} (Código de Erro: {self.codigo_de_erro})"


class CONSOLE_CURSOR_INFO(ctypes.Structure):
    _fields_ = [
        ("dwSize", ctypes.wintypes.DWORD),
        ("bVisible", ctypes.wintypes.BOOL)
    ]


class Terminal:

    def __init__(self):
        self.colunas, self.linhas = shutil.get_terminal_size()

        self.largura = config.LARGURA
        self.altura = config.ALTURA

        self.largura_minima = config.LARGURA_MINIMA
        self.altura_minima = config.ALTURA_MINIMA

        self.configuracao_inicial = None

        self.input_handle = None
        self.output_handle = None

        self.inicializado = False

    def capturar_configuracao_original(self):
        kernel32 = ctypes.windll.kernel32

        # Configuração dos tipos das funções
        kernel32.GetStdHandle.argtypes = [
            ctypes.wintypes.DWORD
        ]
        kernel32.GetStdHandle.restype = ctypes.wintypes.HANDLE

        kernel32.GetConsoleMode.argtypes = [
            ctypes.wintypes.HANDLE,
            ctypes.POINTER(ctypes.wintypes.DWORD)
        ]
        kernel32.GetConsoleMode.restype = ctypes.wintypes.BOOL

        kernel32.GetConsoleTitleW.argtypes = [
            ctypes.wintypes.LPWSTR,
            ctypes.wintypes.DWORD
        ]
        kernel32.GetConsoleTitleW.restype = ctypes.wintypes.DWORD

        kernel32.GetConsoleCursorInfo.argtypes = [
            ctypes.wintypes.HANDLE,
            ctypes.POINTER(CONSOLE_CURSOR_INFO)
        ]
        kernel32.GetConsoleCursorInfo.restype = ctypes.wintypes.BOOL

        # Obtenção dos identificadores
        self.input_handle = kernel32.GetStdHandle(0xFFFFFFF6)
        self.output_handle = kernel32.GetStdHandle(0xFFFFFFF5)

        INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value

        if (
            not self.input_handle
            or not self.output_handle
            or self.input_handle == INVALID_HANDLE_VALUE
            or self.output_handle == INVALID_HANDLE_VALUE
        ):
            raise InitializationError(
                "Não foi possível obter os identificadores do console.",
                codigo_de_erro=206
            )

        # Captura dos modos
        modo_input = ctypes.wintypes.DWORD()
        modo_output = ctypes.wintypes.DWORD()

        resultado_input = kernel32.GetConsoleMode(
            self.input_handle,
            ctypes.byref(modo_input)
        )

        resultado_output = kernel32.GetConsoleMode(
            self.output_handle,
            ctypes.byref(modo_output)
        )

        if not resultado_input or not resultado_output:
            raise InitializationError(
                "Não foi possível capturar os modos do console.",
                codigo_de_erro=207
            )

        # Captura do título
        buffer_titulo = ctypes.create_unicode_buffer(256)

        kernel32.GetConsoleTitleW(
            buffer_titulo,
            len(buffer_titulo)
        )

        titulo = buffer_titulo.value

        # Captura do cursor
        cursor_info = CONSOLE_CURSOR_INFO()

        resultado_cursor = kernel32.GetConsoleCursorInfo(
            self.output_handle,
            ctypes.byref(cursor_info)
        )

        if not resultado_cursor:
            raise InitializationError(
                "Não foi possível capturar as informações do cursor.",
                codigo_de_erro=209
            )

        # Armazenamento da configuração original
        self.configuracao_inicial = {
            "modo_entrada": modo_input.value,
            "modo_saida": modo_output.value,
            "titulo": titulo,
            "cursor_visivel": bool(cursor_info.bVisible),
            "cursor_tamanho": cursor_info.dwSize
        }

    def aplicar_configuracao(self):
        kernel32 = ctypes.windll.kernel32

        # Configuração dos tipos
        kernel32.SetConsoleMode.argtypes = [
            ctypes.wintypes.HANDLE,
            ctypes.wintypes.DWORD
        ]
        kernel32.SetConsoleMode.restype = ctypes.wintypes.BOOL

        kernel32.SetConsoleTitleW.argtypes = [
            ctypes.wintypes.LPCWSTR
        ]
        kernel32.SetConsoleTitleW.restype = ctypes.wintypes.BOOL

        kernel32.SetConsoleCursorInfo.argtypes = [
            ctypes.wintypes.HANDLE,
            ctypes.POINTER(CONSOLE_CURSOR_INFO)
        ]
        kernel32.SetConsoleCursorInfo.restype = ctypes.wintypes.BOOL

        original = self.configuracao_inicial

        # Configuração do modo de entrada
        ENABLE_WINDOW_INPUT = 0x0008
        ENABLE_EXTENDED_FLAGS = 0x0080
        ENABLE_QUICK_EDIT_MODE = 0x0040

        modo_entrada = (
            original["modo_entrada"]
            | ENABLE_WINDOW_INPUT
            | ENABLE_EXTENDED_FLAGS
        ) & ~ENABLE_QUICK_EDIT_MODE

        # Configuração do modo de saída
        ENABLE_PROCESSED_OUTPUT = 0x0001
        ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004

        modo_saida = (
            original["modo_saida"]
            | ENABLE_PROCESSED_OUTPUT
            | ENABLE_VIRTUAL_TERMINAL_PROCESSING
        )

        resultado_input = kernel32.SetConsoleMode(
            self.input_handle,
            modo_entrada
        )

        resultado_output = kernel32.SetConsoleMode(
            self.output_handle,
            modo_saida
        )

        if not resultado_input or not resultado_output:
            raise InitializationError(
                "Não foi possível configurar os modos do console.",
                codigo_de_erro=210
            )

        # Configuração do título
        if not kernel32.SetConsoleTitleW("Pecadores"):
            raise InitializationError(
                "Não foi possível alterar o título do console.",
                codigo_de_erro=211
            )

        # Ocultar o cursor
        cursor_info = CONSOLE_CURSOR_INFO(25, False)

        if not kernel32.SetConsoleCursorInfo(
            self.output_handle,
            ctypes.byref(cursor_info)
        ):
            raise InitializationError(
                "Não foi possível configurar a visibilidade do cursor.",
                codigo_de_erro=212
            )

    def inicializar(self):
        if self.inicializado:
            return

        self.atualizar_dimensoesf()
        self.validar_dimensoes()

        self.capturar_configuracao_original()

        try:
            self.aplicar_configuracao()

        except Exception:
            try:
                self.encerrar()
            except Exception:
                pass

            raise

        self.inicializado = True

    def encerrar(self):
        if self.configuracao_inicial is None:
            return

        kernel32 = ctypes.windll.kernel32
        original = self.configuracao_inicial

        falhas = []

        # Restaurar modo de entrada
        if not kernel32.SetConsoleMode(
            self.input_handle,
            original["modo_entrada"]
        ):
            falhas.append("modo de entrada")

        # Restaurar modo de saída
        if not kernel32.SetConsoleMode(
            self.output_handle,
            original["modo_saida"]
        ):
            falhas.append("modo de saída")

        # Restaurar título
        if not kernel32.SetConsoleTitleW(original["titulo"]):
            falhas.append("título")

        # Restaurar cursor
        cursor_info = CONSOLE_CURSOR_INFO(
            original["cursor_tamanho"],
            original["cursor_visivel"]
        )

        if not kernel32.SetConsoleCursorInfo(
            self.output_handle,
            ctypes.byref(cursor_info)
        ):
            falhas.append("cursor")

        if falhas:
            raise InitializationError(
                f"Falha ao restaurar: {', '.join(falhas)}.",
                codigo_de_erro=213
            )

        self.configuracao_inicial = None
        self.inicializado = False

    def atualizar_dimensoesf(self):
        colunas, linhas = shutil.get_terminal_size()

        if (colunas, linhas) != (self.colunas, self.linhas):
            self.colunas, self.linhas = colunas, linhas
            return self.colunas, self.linhas

        return None

    def validar_dimensoes(self):
        if (
            self.colunas < self.largura_minima
            or self.linhas < self.altura_minima
        ):
            raise ResolutionError(
                "As dimensões físicas do terminal estão abaixo dos valores mínimos.",
                codigo_de_erro=202
            )

        if self.largura <= 0 or self.altura <= 0:
            raise ResolutionError(
                "A largura e a altura devem ser positivas.",
                codigo_de_erro=203
            )

        if (
            self.largura < self.largura_minima
            or self.altura < self.altura_minima
        ):
            raise ResolutionError(
                "A resolução lógica está abaixo das dimensões mínimas.",
                codigo_de_erro=204
            )

        if self.altura > self.linhas or self.largura > self.colunas:
            raise ResolutionError(
                f"O terminal físico (colunas={self.colunas}, "
                f"linhas={self.linhas}) não comporta a resolução lógica.",
                codigo_de_erro=205
            )
