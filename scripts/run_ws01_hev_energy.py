"""Run the free, local WS-01 synthetic HEV energy demonstrator."""
import argparse
import json

from pui89_car.hev_energy import make_synthetic_drive_cycle, write_experiment


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="artifacts/ws01-hev-energy")
    parser.add_argument("--duration", type=int, default=600)
    parser.add_argument("--step", type=int, default=1)
    args = parser.parse_args()
    cycle = make_synthetic_drive_cycle(args.duration, args.step)
    manifest = write_experiment(args.output, cycle)
    print(json.dumps(manifest, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
