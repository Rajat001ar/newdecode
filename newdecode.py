#!/usr/bin/env python3
import base64
import zlib
import marshal
import sys

def try_base64(data: str):
    try:
        return base64.b64decode(data).decode("utf-8", errors="ignore")
    except Exception:
        return None

def try_zlib(data: bytes):
    try:
        return zlib.decompress(data).decode("utf-8", errors="ignore")
    except Exception:
        return None

def try_marshal(data: bytes):
    try:
        obj = marshal.loads(data)
        return str(obj)
    except Exception:
        return None

def decode_file(path):
    with open(path, "rb") as f:
        content = f.read()

    text = content.decode("utf-8", errors="ignore")

    print("[*] Trying base64...")
    decoded = try_base64(text)
    if decoded:
        print("[+] Base64 decoded successfully!")
        print(decoded[:500])  # first 500 chars
        return

    print("[*] Trying zlib...")
    decoded = try_zlib(content)
    if decoded:
        print("[+] Zlib decoded successfully!")
        print(decoded[:500])
        return

    print("[*] Trying marshal...")
    decoded = try_marshal(content)
    if decoded:
        print("[+] Marshal decoded successfully!")
        print(decoded[:500])
        return

    print("[-] Could not decode with base64/zlib/marshal. Might be custom encoding.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} /path/to/encoded_file.py")
        sys.exit(1)

    decode_file(sys.argv[1])