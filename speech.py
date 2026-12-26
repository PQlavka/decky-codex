"""One-shot local decoder. stdin is mono signed 16-bit PCM, 16 kHz."""
import ctypes as c
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import zipfile

vendor = Path(__file__).resolve().parent / "vendor"
ptr, string = c.c_void_p, c.c_char_p


# whisper.cpp 1.8.5, include/whisper.h. whisper_full takes this by value.
class Params(c.Structure):
    _fields_ = (
        [(k, c.c_int) for k in "strategy n_threads n_max_text_ctx offset_ms duration_ms".split()]
        + [(k, c.c_bool) for k in ("translate no_context no_timestamps single_segment print_special "
                                   "print_progress print_realtime print_timestamps token_timestamps").split()]
        + [("thold_pt", c.c_float), ("thold_ptsum", c.c_float), ("max_len", c.c_int),
           ("split_on_word", c.c_bool), ("max_tokens", c.c_int), ("debug_mode", c.c_bool),
           ("audio_ctx", c.c_int), ("tdrz_enable", c.c_bool), ("suppress_regex", string),
           ("initial_prompt", string), ("carry_initial_prompt", c.c_bool), ("prompt_tokens", ptr),
           ("prompt_n_tokens", c.c_int), ("language", string), ("detect_language", c.c_bool),
           ("suppress_blank", c.c_bool), ("suppress_nst", c.c_bool)]
        + [(k, c.c_float) for k in ("temperature max_initial_ts length_penalty temperature_inc "
                                    "entropy_thold logprob_thold no_speech_thold").split()]
        + [("best_of", c.c_int), ("beam_size", c.c_int), ("patience", c.c_float),
           ("callback_pairs", ptr * 10), ("grammar_rules", ptr), ("n_grammar_rules", c.c_size_t),
           ("i_start_rule", c.c_size_t), ("grammar_penalty", c.c_float), ("vad", c.c_bool),
           ("vad_model_path", string), ("vad_params", c.c_uint32 * 6)]
    )


def whisper(cache, expected):
    samples = memoryview(sys.stdin.buffer.read(960000)).cast("h")
    if len(samples) < 3200 or max(map(abs, samples)) < 100:
        return
    audio = (c.c_float * max(16000, len(samples)))()
    for i, sample in enumerate(samples):
        audio[i] = sample / 32768
    # Load only the native CPU libraries. No pip, CPython extension or NumPy.
    wheel = (cache / "runtime.whl").read_bytes()
    if hashlib.sha256(wheel).hexdigest() != expected:
        sys.exit("dc:downloadFailed")
    with tempfile.TemporaryDirectory(dir=cache) as tmp, zipfile.ZipFile(io.BytesIO(wheel)) as archive:
        for name in archive.namelist():
            if name.startswith("pywhispercpp.libs/lib"):
                archive.extract(name, tmp)
        library = next(Path(tmp).glob("pywhispercpp.libs/libwhisper-*.so.1.8.5"))
        lib = c.CDLL(str(library))

        def bind(name, result, *args):
            fn = getattr(lib, "whisper_" + name)
            fn.restype, fn.argtypes = result, args
            return fn

        ctx = bind("init_from_file", ptr, string)(bytes(cache / "base.en.bin"))
        if not ctx:
            sys.exit("dc:whisperFailed")
        try:
            params = bind("full_default_params", Params, c.c_int)(0)
            params.language = b"en"
            params.n_threads = 4
            params.no_context = params.no_timestamps = params.suppress_nst = True
            params.print_progress = params.print_timestamps = False
            params.temperature_inc = 0
            params.best_of = 1
            if bind("full", c.c_int, ptr, Params, ptr, c.c_int)(ctx, params, audio, len(audio)):
                sys.exit("dc:whisperFailed")
            count = bind("full_n_segments", c.c_int, ptr)(ctx)
            segment = bind("full_get_segment_text", string, ptr, c.c_int)
            print(b"".join(segment(ctx, i) for i in range(count)).decode().strip())
        finally:
            bind("free", None, ptr)(ctx)


def vosk():
    lib = c.CDLL(str(vendor / "libvosk.so"))

    def bind(name, result, *args):
        fn = getattr(lib, "vosk_" + name)
        fn.restype, fn.argtypes = result, args
        return fn

    bind("set_log_level", None, c.c_int)(-1)
    model = bind("model_new", ptr, string)(bytes(vendor / "vosk-model-small-ru-0.22"))
    if not model:
        sys.exit("dc:model")
    rec = bind("recognizer_new", ptr, ptr, c.c_float)(model, 16000)
    if not rec:
        sys.exit("dc:voskInit")
    accept = bind("recognizer_accept_waveform", c.c_int, ptr, string, c.c_int)
    result = bind("recognizer_result", string, ptr)
    final = bind("recognizer_final_result", string, ptr)
    parts = []
    while block := sys.stdin.buffer.read(8000):
        status = accept(rec, block, len(block))
        if status < 0:
            sys.exit("dc:audio")
        if status:
            parts.append(json.loads(result(rec))["text"])
    parts.append(json.loads(final(rec))["text"])
    print(" ".join(filter(None, parts)))
    bind("recognizer_free", None, ptr)(rec)
    bind("model_free", None, ptr)(model)


if __name__ == "__main__":
    if sys.argv[1:2] == ["en"]:
        whisper(Path(sys.argv[2]), sys.argv[3])
    else:
        vosk()
