import argparse

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--city",
        required=True,
        choices=["melbourne", "dublin", "zurich", "all"],
    )
    parser.add_argument(
        "--stage",
        required=True,
        choices=["sensors"],
    )
    parser.add_argument(
        "--quick",
        action="store_true",
    )
    args = parser.parse_args()

    mode = "quick" if args.quick else "full"
    print(f"Running step 1 (sensors) for {args.city} ({mode}).")

if __name__ == "__main__":
    main()