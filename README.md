# Search Algorithms Benchmark

Comparison of three string search algorithms: Boyer-Moore, Knuth-Morris-Pratt (KMP), and Rabin-Karp.

## Usage

```bash
python task3.py -f <file> -p <pattern> [-t <iterations>]
```

### Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `-f, --file` | Path to text file | Yes |
| `-p, --pattern` | Pattern to search | Yes |
| `-t, --times` | Number of iterations (default: 1) | No |

### Examples

```bash
# Basic usage
python task3.py -f article1.txt -p "algorithm"

# With custom iterations
python task3.py -f article1.txt -p "search" -t 100

# Long form
python task3.py --file article2.txt --pattern "text" --times 1000
```

## Sample Output

```
File: article1.txt
Pattern: 'algorithm'
Iterations: 1000

=== boyer_moore_search ===
0.2468 sec. | 1000x boyer_moore_search() | 12,657 symbols in text

=== kmp_search ===
0.6601 sec. | 1000x kmp_search() | 12,657 symbols in text

=== rabin_karp_search ===
1.8034 sec. | 1000x rabin_karp_search() | 12,657 symbols in text
```
**Boyer-Moore outperforms the other algorithms.**

### When to Use

- **Boyer-Moore:** Long patterns in large texts (DNA sequences, large documents)
- **KMP:** Patterns with repetitive structure, guaranteed linear time
- **Rabin-Karp:** Searching multiple patterns simultaneously, plagiarism detection
