# Third-party notices

## Speech recognition

Both release archives include the unmodified Linux x86-64 library from
[Vosk 0.3.45](https://pypi.org/project/vosk/0.3.45/) and the
[small Russian model 0.22](https://alphacephei.com/vosk/models) from Alpha Cephei.
See [Apache License 2.0](vendor/Apache-2.0.txt).

## Codex icon

The Codex SVG path in `dist/index.js` comes from
[Lobe Icons](https://github.com/lobehub/lobe-icons/blob/master/packages/static-svg/icons/codex.svg).

MIT License

Copyright (c) 2023 LobeHub

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.


## Codex CLI

The Full build embeds the unmodified Linux x86-64 musl package from
[OpenAI Codex 0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0).
The standard build downloads it on first use if needed. See the
[Apache License 2.0](vendor/Apache-2.0.txt) and upstream notice below.

OpenAI Codex
Copyright 2025 OpenAI

This project includes code derived from [Ratatui](https://github.com/ratatui/ratatui), licensed under the MIT license.
Copyright (c) 2016-2022 Florian Dehau
Copyright (c) 2023-2025 The Ratatui Developers

## Optional English dictation

The plugin downloads the [pywhispercpp 1.5.3 wheel](https://pypi.org/project/pywhispercpp/1.5.3/)
for its native [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and ggml CPU libraries
and [quantized base.en weights](https://huggingface.co/ggerganov/whisper.cpp)
derived from [OpenAI Whisper](https://github.com/openai/whisper/blob/main/LICENSE).
These downloads are separate from both ZIP archives. See the upstream projects for licenses.
