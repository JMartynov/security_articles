#!/usr/bin/env python3
"""Standalone pure-stdlib lab: split Content-Length reads & UTF-16 offset math.

Demonstrates:
1. Chunked pipe short reads (<= 3 bytes/call) reassembled via exact-byte reading.
2. Framing validation (duplicate Content-Length, oversized header, non-dict JSON).
3. Why naive Python str indexing breaks on non-BMP emoji (U+1F680) and U+2028,
   and how UTF-16 code-unit math aligns with LSP 3.17 positions.
"""

from __future__ import annotations

import io
import json
import re
from typing import Any, BinaryIO

MAX_CONTENT_LENGTH = 16 * 1024 * 1024
_LINE_BREAK_RE = re.compile(r"\r\n|\r|\n")


class InvalidRequestError(ValueError):
    """Valid JSON payload that is not a JSON-RPC object."""


class ChunkedStream(io.BytesIO):
    """Simulates a stdio pipe returning at most `max_chunk` bytes per read()."""

    def __init__(self, initial_bytes: bytes, max_chunk: int = 3) -> None:
        super().__init__(initial_bytes)
        self.max_chunk = max_chunk
        self.read_calls = 0

    def read(self, size: int | None = -1) -> bytes:
        self.read_calls += 1
        if size is None or size < 0:
            return super().read(self.max_chunk)
        return super().read(min(size, self.max_chunk))


def _read_exact(stream: BinaryIO, size: int) -> bytes:
    chunks: list[bytes] = []
    remaining = size
    while remaining > 0:
        chunk = stream.read(remaining)
        if not chunk:
            break
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def read_message(stream: BinaryIO) -> dict[str, Any] | None:
    headers: dict[str, str] = {}
    while True:
        raw_line = stream.readline()
        if not raw_line:
            if not headers:
                return None
            raise ValueError("Unexpected EOF while reading LSP headers")
        if raw_line in (b"\r\n", b"\n"):
            break
        line = raw_line.decode("ascii").rstrip("\r\n")
        if ":" not in line:
            raise ValueError(f"Malformed LSP header line: {line!r}")
        name, value = line.split(":", 1)
        key = name.strip().lower()
        if key == "content-length" and "content-length" in headers:
            raise ValueError("Duplicate Content-Length header")
        headers[key] = value.strip()

    raw_len = headers.get("content-length")
    if raw_len is None:
        raise ValueError("Missing Content-Length header")
    length = int(raw_len)
    if length < 0 or length > MAX_CONTENT_LENGTH:
        raise ValueError(f"Out-of-bounds Content-Length: {length}")

    body = _read_exact(stream, length)
    if len(body) < length:
        raise ValueError(f"Short body: expected {length}, got {len(body)}")

    payload = json.loads(body.decode("utf-8"))
    if not isinstance(payload, dict):
        raise InvalidRequestError("Payload must be a JSON object")
    return payload


def _split_lines_keepends(text: str) -> list[str]:
    lines: list[str] = []
    pos = 0
    for m in _LINE_BREAK_RE.finditer(text):
        lines.append(text[pos : m.end()])
        pos = m.end()
    if pos < len(text):
        lines.append(text[pos:])
    return lines


def _utf16_len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


def _position_to_offset(text: str, line: int, character: int) -> int:
    lines = _split_lines_keepends(text)
    if line < 0:
        return 0
    if line >= len(lines):
        return len(text)
    offset = sum(len(ln) for ln in lines[:line])
    body = lines[line].rstrip("\r\n")
    utf16_pos = 0
    col = 0
    while col < len(body) and utf16_pos < character:
        utf16_pos += 2 if ord(body[col]) > 0xFFFF else 1
        col += 1
    return offset + col


def _naive_position_to_offset(text: str, line: int, character: int) -> int:
    """Broken naive implementation using splitlines() and Python codepoint indexing."""
    lines = text.splitlines(keepends=True)
    return sum(len(ln) for ln in lines[:line]) + character


def main() -> None:
    print("=== 1. Split Content-Length Stdio Framing ===")
    msg = {"jsonrpc": "2.0", "id": 1, "method": "demo", "params": {"tag": "🚀 mcp"}}
    body = json.dumps(msg, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    frame = f"Content-Length: {len(body)}\r\n\r\n".encode("ascii") + body

    pipe = ChunkedStream(frame, max_chunk=3)
    decoded = read_message(pipe)
    print(f"Frame bytes: {len(frame)} | Body bytes: {len(body)} | Short read() calls: {pipe.read_calls}")
    print(f"Decoded intact: {decoded == msg}")

    for label, bad in [
        ("non-dict JSON []", b"Content-Length: 2\r\n\r\n[]"),
        ("duplicate header", b"Content-Length: 2\r\nContent-Length: 2\r\n\r\n{}"),
    ]:
        try:
            read_message(io.BytesIO(bad))
        except ValueError as exc:
            print(f"Rejected {label}: {type(exc).__name__}: {exc}")

    print("\n=== 2. UTF-16 Surrogate Pairs & U+2028 Line Breaks ===")
    config = (
        "// note with U+2028\u2028separator\n"
        '{"mcpServers":{"🚀":{"args":["@demo/vulnerable-mcp@1.0.0"]}}}\n'
    )
    target = "1.0.0"
    ver_idx = config.index(target)
    line_start = config.rindex("\n", 0, ver_idx) + 1
    lsp_char_start = _utf16_len(config[line_start:ver_idx])
    lsp_char_end = lsp_char_start + _utf16_len(target)
    print(f"LSP position for {target!r}: line=1, character={lsp_char_start}..{lsp_char_end}")

    naive_s = _naive_position_to_offset(config, 1, lsp_char_start)
    naive_e = _naive_position_to_offset(config, 1, lsp_char_end)
    print(f"Naive splitlines()+codepoint slice: {config[naive_s:naive_e]!r} (WRONG)")

    exact_s = _position_to_offset(config, 1, lsp_char_start)
    exact_e = _position_to_offset(config, 1, lsp_char_end)
    patched = config[:exact_s] + "1.2.0" + config[exact_e:]
    print(f"UTF-16 _position_to_offset slice:   {config[exact_s:exact_e]!r} (EXACT)")
    print(f"Patched line: {_split_lines_keepends(patched)[1].rstrip(chr(13) + chr(10))}")


if __name__ == "__main__":
    main()
