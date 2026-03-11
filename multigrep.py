#!/usr/bin/env python3
"""multigrep - Grep for multiple patterns. Zero deps."""
import sys,re
def main():
    if len(sys.argv)<2:print('Usage: multigrep.py <p1> <p2> ... -- [files]');sys.exit(1)
    pats=[];files=[];after_sep=False
    for a in sys.argv[1:]:
        if a=='--':after_sep=True;continue
        if after_sep:files.append(a)
        else:pats.append(re.compile(a))
    sources=[(f,open(f)) for f in files] if files else [('stdin',sys.stdin)]
    for name,src in sources:
        for i,line in enumerate(src,1):
            matched=[p.pattern for p in pats if p.search(line)]
            if matched:
                prefix=f'{name}:{i}: ' if files else ''
                print(f'{prefix}{line.rstrip()}')
if __name__=='__main__':main()
