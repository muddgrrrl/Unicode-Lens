import argparse
import sys
from pathlib import Path
import unicodedata

parser = argparse.ArgumentParser(description='Inspect each Unicode character in a string, including invisible marks, character names and general categories.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    for char in data.removesuffix('\n'):
        name = unicodedata.name(char, '(unnamed)')
        print(f'U+{ord(char):04X} {unicodedata.category(char)} {name}')
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
