*This project has been created as part of the 42 curriculum by mitavare, dboryey.*

# push_swap

## Description

`push_swap` sorts a stack of integers using only two stacks (`a` and `b`) and a
fixed set of 11 operations (`sa sb ss pa pb ra rb rr rra rrb rrr`). The program
prints, on the standard output, the list of operations that sorts stack `a` in
ascending order (smallest number on top), one operation per line.

The goal of the project is to experience algorithmic complexity in a concrete
way: the cost of an algorithm is measured in **number of push_swap operations
generated**, not in CPU time.

The binary embeds four strategies and can pick one at runtime:

| Flag         | Strategy                  | Complexity (in operations) |
|--------------|---------------------------|----------------------------|
| `--simple`   | Selection sort            | O(n^2)                     |
| `--medium`   | Chunk-based sort          | O(n * sqrt(n))             |
| `--complex`  | Radix sort (LSD, binary)  | O(n log n)                 |
| `--adaptive` | Chosen from the disorder  | see below (default)        |

An optional `--bench` flag prints a report on `stderr` (disorder, strategy,
complexity class, total operations and the count of each operation).

## Instructions

### Compilation

```
make          # builds libft and push_swap
make clean    # removes object files
make fclean   # removes object files and binaries
make re       # fclean + all
```

### Usage

```
./push_swap [--simple | --medium | --complex | --adaptive] [--bench] <integers...>
```

Numbers can be given as separate arguments or inside one quoted string.

```
$> ./push_swap 2 1 3 6 5 8
$> ./push_swap --complex "4 67 3 87 23"
$> ./push_swap --bench --medium 5 4 3 2 1 > /dev/null
$> ARG="4 67 3 87 23"; ./push_swap $ARG | ./checker_linux $ARG
OK
```

On invalid input (non-integer, out of `int` range, duplicates) the program
prints `Error` followed by a newline on `stderr`. With no arguments it prints
nothing.

## Algorithms

All algorithms work on the *rank* of each number (its position in the sorted
order, `0 .. n-1`), stored in the `index` field of each node. This makes
negative numbers and large values irrelevant to the sorting logic.

### Disorder metric

Before any move we compute the disorder: the number of pairs `(i, j)` with
`i < j` and `a[i] > a[j]`, divided by the total number of pairs. It is `0` for a
sorted stack and `1` for a reversed one. It is computed once in `main` and kept
in `data->disorder`.

### Simple: selection sort, O(n^2)

Repeat n times: find the smallest remaining element in `a`, rotate it to the
top using the shortest direction (`ra` or `rra`), and push it to `b`. At the end
push everything back to `a`; since the smallest was pushed first, it ends up on
top after the `pa` sequence.

*Complexity:* each of the n iterations costs at most n/2 rotations plus one
`pb`, and there are n final `pa`, so the total is O(n^2). Extra space: O(1)
(nodes are moved, not copied).

### Medium: chunks, O(n * sqrt(n))

The ranks are split into chunks of about `2.5 * sqrt(n)` elements. For each
chunk, `a` is scanned and the elements belonging to the chunk are pushed to `b`
(elements from the lower half of the chunk are also rotated to the bottom of
`b` with `rb`). Then, while `b` is not empty, the largest element is rotated to
the top of `b` by the shortest direction and pushed to `a`.

*Complexity:* there are O(sqrt(n)) chunks and each needs one pass over `a`
(at most n rotations), giving O(n * sqrt(n)) for the push phase. When pulling
back, the maximum is always within O(sqrt(n)) positions of one end of `b`, so
the pull phase also costs O(n * sqrt(n)). Extra space: O(1).

### Complex: radix sort, O(n log n)

LSD radix sort on the ranks, one bit per pass. In each pass, for the n elements
of `a`: if the current bit is 1 do `ra`, otherwise `pb`; then push all of `b`
back with `pa`. After `ceil(log2 n)` passes the stack is sorted. We stop early
if `a` is already sorted after a pass.

*Complexity:* each pass costs at most 2n operations and there are
`ceil(log2 n)` passes, so the total is O(n log n). Extra space: O(1).

### Adaptive

The adaptive strategy reads the disorder and picks one of the methods above:

| Disorder             | Method  | Complexity     |
|----------------------|---------|----------------|
| `< 0.2`              | Simple  | O(n^2)         |
| `0.2 <= d < 0.5`     | Medium  | O(n * sqrt(n)) |
| `>= 0.5`             | Complex | O(n log n)     |

Stacks with 2 to 5 elements are handled by a hardcoded routine (`sort_small`)
with a constant number of operations (at most 2 for 3 elements and at most 10
for 5 elements).

*Rationale for the thresholds* (the limits come from the subject; this is what
we measured with them). Operations for n = 100 / n = 500:

| Input                       | disorder | simple | medium | complex |
|-----------------------------|----------|--------|--------|---------|
| almost sorted (few swaps)   | ~0.00    | 206 / 1046 | 307 / 1528 | 1084 / 6784 |
| local shuffles              | ~0.04    | 401 / 2236 | 463 / 3334 | 1084 / 6784 |
| random                      | ~0.52    | ~1450 / ~32500 | ~640 / ~5740 | 1084 / 6784 |

Close to sorted, the selection-based method is the cheapest because few
rotations are needed. For random inputs the chunk method is the best of the
three, and the radix sort is the only one whose cost does not depend on the
input structure, so it is the safe choice for high disorder. Note that a
perfectly reversed stack has disorder 1 and is sent to radix, even though the
simple method would be cheaper for it; that is a consequence of the thresholds
imposed by the subject.

*Upper bounds:* the adaptive strategy runs exactly one of the methods above, so
in the push_swap model its cost is O(n^2) when `disorder < 0.2`,
O(n * sqrt(n)) when `0.2 <= disorder < 0.5` and O(n log n) otherwise, with O(1)
extra space besides the stacks.

## Benchmarks

Measured with random permutations (operations):

| n   | simple  | medium      | complex | adaptive (default) |
|-----|---------|-------------|---------|--------------------|
| 100 | ~1450   | ~640        | 1084    | 599 - 1084         |
| 500 | ~32500  | ~5740       | 6784    | 5512 - 6784        |

The adaptive result varies because inputs with disorder slightly under `0.5`
use the medium method and inputs slightly over use radix.

## Contributions

- **mitavare:** argument parsing and error handling, Makefile, the small /
  complex / adaptive strategies, the `--bench` mode, testing, debugging and this README.
- **dboryey:** project structure and header, the 11 operations, data and stack
  utilities, disorder computation, the simple and medium strategies, the
  find/rotation helpers.

Both of us reviewed and can explain every part of the code.

## Resources

- Wikipedia: *Sorting algorithm*, *Selection sort*, *Radix sort*,
  *Big O notation*.
- D. Knuth, *The Art of Computer Programming*, vol. 3: Sorting and Searching.

### Use of AI

AI was used as a support tool to clarify project requirements, identify potential errors in the code and improve the wording of this README. The implementation and final verification of the project were carried out by the authors.
