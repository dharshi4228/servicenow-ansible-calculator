import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("--a", type=int, required=True)
parser.add_argument("--b", type=int, required=True)

args = parser.parse_args()

result = args.a + args.b

print(json.dumps({
    "a": args.a,
    "b": args.b,
    "sum": result
}))
