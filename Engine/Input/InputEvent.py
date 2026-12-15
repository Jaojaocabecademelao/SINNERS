"""
Classes de representação para os eventos de teclado dentro da API Windows, importa enum e dataclasses
"""

import enum, dataclasses


class InputEventType(enum.Enum):
    """
    Classe/Enumeração de estado das teclas, atualmente possui 2 possíveis tipos:
    1. PRESSIONADA: evento que indica que uma tecla foi pressionada.
    2. SOLTA: evento que indica que uma tecla foi liberada.
    """
    PRESSIONADA = 1
    SOLTA = 2

@dataclasses.dataclass
class InputEvent:
    """
    Classe de evento das teclas, atualmente possui 3 atributos:
    1. key - A tecla propriamente dita, string.
    2. event_type - Classe InputEventType, tipo enum.Enum.
    3. repeat_count - Integer, representa a quantidade de repetições da tecla.
    """
    key: str
    event_type: InputEventType
    repeat_count: int

def main():
    instancia = InputEvent('X', event_type=InputEventType.PRESSIONADA, repeat_count=1)
    print(instancia)

if __name__ == "__main__":
    main()


import ctypes

"""typedef struct _KEY_EVENT_RECORD {
    BOOL  bKeyDown; - i32
    WORD  wRepeatCount; - i16
    WORD  wVirtualKeyCode; - i16
    WORD  wVirtualScanCode; - i16
    union {
        WCHAR UnicodeChar; wchar
        CHAR  AsciiChar; char
    } uChar;
    DWORD dwControlKeyState; - i32
} KEY_EVENT_RECORD;"""
class UnicodeCharRecord(ctypes.Union):
    _fields_  = [
        ("UnicodeChar", ctypes.c_wchar),
        ("AsciiChar", ctypes.c_char),
    ]

class KEY_EVENT_RECORD(ctypes.Structure):
    _fields_ = [
        ("bKeyDown", ctypes.c_int32),
        ("wRepeatCount", ctypes.c_int16),
        ("wVirtualKeyCode", ctypes.c_int16),
        ("wVirtualScanCode", ctypes.c_int16),
        ("uChar", UnicodeCharRecord),
        ("dwControlKeyState", ctypes.c_int32)
    ]

def main():
    key_event = KEY_EVENT_RECORD(1, 2506, 992, 232, UnicodeCharRecord(UnicodeChar='a'), 1213123)

    print(key_event._fields_)
if __name__ == "__main__":
    main()