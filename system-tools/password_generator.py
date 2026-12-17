"""Generate strong random passwords using the secrets module.

Example:
    python password_generator.py --length 20 --count 5
"""
import argparse, secrets, string

def generate(length, symbols=True):
    alphabet=string.ascii_letters+string.digits+(string.punctuation if symbols else "")
    while True:
        pw="".join(secrets.choice(alphabet) for _ in range(length))
        if (any(c.islower() for c in pw) and any(c.isupper() for c in pw)
                and any(c.isdigit() for c in pw)):
            return pw

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--length", type=int, default=16)
    p.add_argument("--count", type=int, default=1)
    p.add_argument("--no-symbols", action="store_true")
    a=p.parse_args()
    if a.length<8: raise SystemExit("Use a length of at least 8.")
    for _ in range(a.count):
        print(generate(a.length, symbols=not a.no_symbols))

if __name__=="__main__": main()
