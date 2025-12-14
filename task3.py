import sys
from timeit import timeit
from pathlib import Path
import argparse
from searching_algorithms import boyer_moore_search, kmp_search, rabin_karp_search

def parse_args():
    parser = argparse.ArgumentParser(description="Search text in file using different algorithms")
    parser.add_argument("-f", "--file", type=str, required=True, help="File where to do searching")
    parser.add_argument("-p", "--pattern", type=str, required=True, help="Pattern to search")
    parser.add_argument("-t", "--times", type=int, default=10, help="Number of iterations (default: 10)")
    
    return parser.parse_args()

def benchmark_search(func_name, text="", pattern="", times=10):
    setup = f"""text = {repr(text)}
pattern = {repr(pattern)}"""
    stmt = f"{func_name}(text, pattern)"
    size = len(text)
    time = timeit(stmt=stmt, number=times, setup=setup, globals=globals())
    print(f"{time:.4f} sec. | {times}x {func_name}() | {size:,} symbols in text")    

def main(args):
    file_path = Path(args.file)
    
    if not file_path.exists():
        print(f"Error: File '{args.file}' not found")
        sys.exit(1)
    
    text = file_path.read_text(encoding='utf-8')
    pattern = args.pattern
    times = args.times
    
    print(f"File: {args.file}")
    print(f"Pattern: '{pattern}'")
    print(f"Iterations: {times}\n")
    
    print("=== boyer_moore_search ===")
    benchmark_search("boyer_moore_search", text, pattern, times)

    print("\n=== kmp_search ===")
    benchmark_search("kmp_search", text, pattern, times)
    
    print("\n=== rabin_karp_search ===")
    benchmark_search("rabin_karp_search", text, pattern, times)


if __name__ == "__main__":
    try:
        main(parse_args())
    except KeyboardInterrupt:
        print("\nProgram terminated by user")
        sys.exit(0)
    except Exception as e:
        print(e)

