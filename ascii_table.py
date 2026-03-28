#!/usr/bin/env python3
"""ASCII and Unicode character reference table."""
import sys

def show_ascii(start=32, end=126):
    print(f"{'Dec':>4} {'Hex':>4} {'Oct':>4} {'Bin':>8}  Chr")
    print('-' * 30)
    for i in range(start, end + 1):
        c = chr(i) if 32 <= i <= 126 else '.'
        print(f"{i:4d} {i:4x} {i:4o} {i:08b}  {c}")

def lookup(s):
    for c in s:
        o = ord(c)
        print(f"'{c}' → Dec:{o} Hex:0x{o:02x} Oct:0{o:o} Bin:{o:08b} Name:{repr(c)}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        show_ascii()
    elif sys.argv[1] == '--range':
        show_ascii(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == '--lookup':
        lookup(' '.join(sys.argv[2:]))
    else:
        lookup(' '.join(sys.argv[1:]))
