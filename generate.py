"""
SYNTHETIC HUMAN BEHAVIOR DATA GENERATOR
Main entry point — run from command line or import as module.

Usage:
    python generate.py --records 1000 --format csv --output data/profiles.csv
    python generate.py --records 500 --format json --output data/profiles.json
    python generate.py --records 100 --format both --output data/profiles

Options:
    --records   Number of profiles to generate (default: 100)
    --format    Output format: csv | json | both (default: csv)
    --output    Output file path without extension (default: output/profiles)
    --seed      Random seed for reproducibility (default: random)
    --workers   Parallel workers for large batches (default: 4)
"""

import argparse
import json
import csv
import os
import sys
import time
import random
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.profile_builder import generate_profile


def generate_batch(start_id: int, count: int, seed: int) -> list:
    """Generate a batch of profiles (designed for multiprocessing)."""
    random.seed(seed + start_id)
    return [generate_profile(start_id + i) for i in range(count)]


def generate_all(n: int, seed: int, workers: int = 4) -> list:
    """Generate n profiles using parallel workers."""
    if n <= 200 or workers == 1:
        random.seed(seed)
        profiles = []
        for i in range(n):
            if (i + 1) % 50 == 0:
                print(f"  Generated {i + 1}/{n} profiles...", flush=True)
            profiles.append(generate_profile(i + 1))
        return profiles

    # For large batches, split into chunks and use parallel workers
    chunk_size = max(50, n // workers)
    chunks = []
    start = 1
    while start <= n:
        end = min(start + chunk_size - 1, n)
        chunks.append((start, end - start + 1))
        start = end + 1

    all_profiles = []
    with ProcessPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(generate_batch, s, c, seed): (s, c)
            for s, c in chunks
        }
        completed = 0
        for future in as_completed(futures):
            batch = future.result()
            all_profiles.extend(batch)
            completed += len(batch)
            print(f"  Generated {completed}/{n} profiles...", flush=True)

    # Sort by profile_id
    all_profiles.sort(key=lambda p: p["profile_id"])
    return all_profiles


def save_csv(profiles: list, path: str):
    if not profiles:
        print("No profiles to save.")
        return
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    keys = list(profiles[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(profiles)
    print(f"  ✅ CSV saved → {path}  ({len(profiles)} rows × {len(keys)} columns)")


def save_json(profiles: list, path: str):
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(profiles, f, indent=2, default=str)
    print(f"  ✅ JSON saved → {path}  ({len(profiles)} records)")


def print_sample(profile: dict):
    print("\n── SAMPLE PROFILE (first record) ─────────────────────────────────")
    for k, v in list(profile.items())[:40]:
        print(f"   {k:<45} {v}")
    print(f"   ... and {len(profile) - 40} more columns")
    print("──────────────────────────────────────────────────────────────────\n")


def main():
    parser = argparse.ArgumentParser(description="Synthetic Human Behavior Data Generator")
    parser.add_argument("--records", type=int, default=100, help="Number of profiles to generate")
    parser.add_argument("--format", choices=["csv", "json", "both"], default="csv", help="Output format")
    parser.add_argument("--output", default="output/profiles", help="Output path (no extension)")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    parser.add_argument("--workers", type=int, default=1, help="Parallel workers (1 = no parallelism)")
    parser.add_argument("--preview", action="store_true", help="Print first profile to console")
    args = parser.parse_args()

    seed = args.seed if args.seed is not None else random.randint(0, 999999)
    print(f"\n{'='*60}")
    print(f"  SYNTHETIC PROFILE GENERATOR")
    print(f"{'='*60}")
    print(f"  Records  : {args.records}")
    print(f"  Format   : {args.format}")
    print(f"  Output   : {args.output}")
    print(f"  Seed     : {seed}")
    print(f"  Workers  : {args.workers}")
    print(f"{'='*60}\n")

    t0 = time.time()
    print("Generating profiles...")
    profiles = generate_all(args.records, seed, args.workers)
    elapsed = time.time() - t0

    print(f"\nGenerated {len(profiles)} profiles in {elapsed:.2f}s "
          f"({elapsed/len(profiles)*1000:.1f} ms/profile)\n")

    if profiles:
        col_count = len(profiles[0])
        print(f"  Column count per profile: {col_count}")

        if args.preview:
            print_sample(profiles[0])

        if args.format in ["csv", "both"]:
            save_csv(profiles, args.output + ".csv")
        if args.format in ["json", "both"]:
            save_json(profiles, args.output + ".json")

    print("\nDone. ✅\n")


if __name__ == "__main__":
    main()