"""Código de Backend para Console Windows em python, utiliza ctypes."""

from ctypes import wintypes
import InputBackend

class WindowsConsole(InputBackend.InputBackend):
    def __init__(self, input_handle: wintypes.HANDLE) -> None:
        """
        Método de inicialização, recebe o input_handle presente em Terminal.py como um HANDLE em C.
        """
        self.input_handle = input_handle