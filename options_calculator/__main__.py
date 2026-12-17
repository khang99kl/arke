import argparse, json
from .core import black_scholes, binomial

def main(argv=None):
    p = argparse.ArgumentParser(prog="options-calculator")
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("price", help="price an option (Black-Scholes + binomial)")
    a.add_argument("--type", choices=["call", "put"], default="call")
    a.add_argument("--S", type=float, required=True)
    a.add_argument("--K", type=float, required=True)
    a.add_argument("--T", type=float, required=True)
    a.add_argument("--r", type=float, default=0.05)
    a.add_argument("--sigma", type=float, default=0.2)
    arg = p.parse_args(argv)
    if arg.cmd == "price":
        out = black_scholes(arg.type, arg.S, arg.K, arg.T, arg.r, arg.sigma)
        out["binomial"] = binomial(arg.type, arg.S, arg.K, arg.T, arg.r, arg.sigma)
        out["breakeven"] = round(arg.K + out["price"] if arg.type == "call" else arg.K - out["price"], 2)
        print(json.dumps(out, indent=2))
    else:
        p.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
