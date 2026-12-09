import argparse

parser = argparse.ArgumentParser()
parser.add_argument("price", type=float)
parser.add_argument("type")
args = parser.parse_args()
print(args.price, args.type)
