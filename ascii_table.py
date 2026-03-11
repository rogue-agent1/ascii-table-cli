#!/usr/bin/env python3
"""ascii_table - Print ASCII table. Zero deps."""
import sys
def main():
    print(f'{"Dec":>4s} {"Hex":>4s} {"Oct":>4s} {"Char":>5s}   {"Dec":>4s} {"Hex":>4s} {"Oct":>4s} {"Char":>5s}')
    print('-'*50)
    for i in range(32,80):
        j=i+48
        c1=chr(i) if i>=32 else f'^{chr(i+64)}'
        c2=chr(j) if j<127 else ''
        line=f'{i:>4d} {i:>4x} {i:>4o} {c1:>5s}'
        if j<127:line+=f'   {j:>4d} {j:>4x} {j:>4o} {chr(j):>5s}'
        print(line)
if __name__=='__main__':main()
