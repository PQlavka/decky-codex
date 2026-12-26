"""One-shot Vosk decoder. stdin is mono signed 16-bit PCM, 16 kHz."""
import ctypes as c
import json
from pathlib import Path
import sys

vendor = Path(__file__).resolve().parent / "vendor"
lib = c.CDLL(str(vendor / "libvosk.so"))
ptr, string = c.c_void_p, c.c_char_p

def bind(name, result, *args):
    fn = getattr(lib, "vosk_" + name)
    fn.restype, fn.argtypes = result, args
    return fn

bind("set_log_level", None, c.c_int)(-1)
model = bind("model_new", ptr, string)(bytes(vendor / "vosk-model-small-ru-0.22"))
if not model:
    sys.exit("Не удалось открыть модель Vosk")
rec = bind("recognizer_new", ptr, ptr, c.c_float)(model, 16000)
if not rec:
    sys.exit("Ошибка инициализации Vosk")
accept = bind("recognizer_accept_waveform", c.c_int, ptr, string, c.c_int)
result = bind("recognizer_result", string, ptr)
final = bind("recognizer_final_result", string, ptr)
parts = []
while block := sys.stdin.buffer.read(8000):
    status = accept(rec, block, len(block))
    if status < 0:
        sys.exit("Ошибка обработки звука")
    if status:
        parts.append(json.loads(result(rec))["text"])
parts.append(json.loads(final(rec))["text"])
print(" ".join(filter(None, parts)))
bind("recognizer_free", None, ptr)(rec)
bind("model_free", None, ptr)(model)
