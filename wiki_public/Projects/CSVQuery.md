---
type: project
subject: Projects
---
# CSVQuery

Index: [[Projects/index|Projects]] · Repository: [github.com/FaridaminAlireza/CSVQuery](https://github.com/FaridaminAlireza/CSVQuery)

A command-line tool in **C++20** for running simple, database-like queries on a CSV file — unique values, group by, filter, sort, reverse, display — without writing any code. The point of the project was as much the *how* as the *what*: it was a first C++ project, and the data structures behind the queries (linked list, hash table, binary search tree, stack, dictionary, merge sort) are written by hand instead of taken from the standard library.

## Key idea

### What it does

You start it with a CSV file, then type commands in an interactive loop:

| Command | Result | Data structure behind it |
|---|---|---|
| `unique_values <column>` | the distinct values of a column, sorted | binary search tree, in-order traversal |
| `group_by <col> [<col> …]` | records grouped by one or more columns | hash table (chaining), key = the column values |
| `filter_by <column> <v1> <v2> …` | records whose column equals one of the values | hash table index on the column |
| `sort_by <column>` | records sorted by a column | merge sort |
| `reverse` | records in reverse order | stack |
| `display` | all records | — |
| `exit` | quit | — |

### How it works

```
CSV file
  │  scripts/create_struct_file.py   reads the header line
  ▼
include/data_store/record.hpp        generated: struct Record { string <col>; … }
  │                                  + member_mapper: column name → &Record::<col>
  ▼
csv_to_binary()                      one Record per row, written to data/cache/<name>.bin
  │
  ▼
interactive loop (src/commands.cpp)
  get_command_type()  →  AlgorithmFactory::create_algorithm()  →  algorithm->execute()
```

1. **Code generation.** A Python script reads the CSV header and writes a C++ `struct Record` with one `string` field per column, a constructor, a print function, and `member_mapper`: a map from a column name to a *pointer to member* (`string Record::*`). That map is what lets the C++ code pick a column by name at run time (`record.*member_mapper["Age"]`).
2. **Binary cache.** On first use the CSV is converted to a binary file of fixed-size `Record`s in `data/cache/`. Later runs find the file in the cache (a hand-written dictionary keyed by the file name) and skip the conversion. Fixed-size records also allow random access: record $i$ starts at byte $i \cdot \texttt{sizeof(Record)}$, which `group_by` and `filter_by` use to read only the matching records.
3. **Commands.** Each query is a class derived from `BaseAlgorithm` with an `execute(command, binary_file)` method. `AlgorithmFactory` maps the command word to the right class (**factory pattern**, polymorphic `execute`), and `AlgorithmLogger` prints the result.

### The hand-written data structures

| Structure | File | Notes |
|---|---|---|
| Doubly linked list | `data_structures/linked_list.hpp` | used as the chain inside each hash bucket |
| Hash table | `data_structures/hash_table.hpp`, `hash_functions.hpp` | separate chaining, 10,000 buckets; each entry keeps the list of record indices with that value |
| Hash functions | `hash_functions.hpp` | character-sum hash for strings, polynomial rolling hash ($p = 31$, $m = 10^9 + 7$) for multi-column keys |
| Dictionary | `data_structures/dictionary.hpp` | key → value map on the same hash table idea; used for the file cache |
| Binary search tree | `data_structures/binary_tree.hpp` | duplicates ignored, in-order traversal returns sorted unique values |
| Stack | `data_structures/stack.hpp` | push all records, pop to reverse |
| Red–black tree | `todo/red_black_tree.hpp` | work in progress, not used yet |

## Example

```bash
./run.sh data/input/mock_data.csv
> unique_values Country
> group_by Country Job
> filter_by Country Netherlands Canada
> sort_by Salary
> exit
```

`scripts/create_mock_csv.py` generates the mock data set (ID, Name, Age, Country, Email, Phone, Job, Company, Salary).

## Code

```
CSVQuery/
├── run.sh                    build + run: venv, generate Record, make, start ./CMD
├── CMakeLists.txt            C++20, executable CMD, GoogleTest tests
├── src/commands.cpp          main(): cache, command loop
├── include/
│   ├── algorithms/           filter, group, reverse, select (display), set (unique), sort,
│   │                         alg_interface (BaseAlgorithm), alg_factory, alg_logger
│   ├── data_store/           record.hpp (generated), csv_to_binary, load_records, cache
│   ├── data_structures/      linked_list, hash_table, hash_functions, dictionary,
│   │                         binary_tree, stack, index_manager
│   └── utils.hpp
├── scripts/                  create_struct_file.py, create_mock_csv.py
├── tests/                    10 GoogleTest files (bst, cache, dictionary, linked list, hash, each query)
└── todo/                     red–black tree (unfinished)
```

Build and test: `cmake -S . -B build && cmake --build build && ctest --test-dir build`.

## Pitfalls

> [!warning] ⁂ !
> Points found while reading the code, worth fixing before showing the project:
>
> 1. **Writing `std::string` as raw bytes.** `csv_to_binary` writes each `Record` with `reinterpret_cast<const char*>(record), sizeof(Record)`, and `load_records` reads it back the same way. A `std::string` holds a pointer to heap memory, so this only round-trips for short strings stored inside the object (small-string optimisation, about 15 characters in libstdc++ and 22 in libc++). A longer value, e.g. an e-mail address, is written as a dangling pointer, and reading it in a later run is undefined behaviour. Fix: serialise each field (length + bytes), or use fixed-size `char[N]` fields.
> 2. **Memory leaks.** `new Record()` in the conversion and load loops, and the `new …Algorithm()` from the factory in `main`, are never deleted. Use values or `std::unique_ptr`.
> 3. **Unknown column name.** `member_mapper[column]` creates a null member pointer for a name that is not a column, and dereferencing it crashes. Check with `member_mapper.find` first.
> 4. **Negative hash index.** The polynomial hash uses `c - 'a' + 1`, which is negative for capitals, digits and spaces, so `hash % capacity` can be negative and index outside the table. The character-sum hash has the same risk for non-ASCII bytes (signed `char`). Cast to `unsigned char` and use an unsigned result.
> 5. **Merge sort cost and stability.** After each merge the code erases and re-inserts the range in the `vector`, which shifts every later element: $O(n)$ extra work per merge, so the whole sort is closer to $O(n^2)$ than $O(n \log n)$. It also takes from the right half on ties (`<`), so it is not stable — see [[Merge sort]] and [[Sorting stability]]. Merging into a temporary buffer and copying back fixes both.
> 6. **CSV parsing.** Splitting on every comma breaks on quoted fields such as `"Amsterdam, NL"`. Header names must also be valid C++ identifiers, because they become struct field names.
> 7. **`run.sh`.** `cd build/ make` runs `cd` with two arguments and does not build; it should be `cmake --build build` (or `cd build && make`). The build directory is also never created by the script.

## Related

- [[Linked list]], [[Binary tree]], [[Counting with hash tables]], [[Merge sort]], [[Sorting stability]]
- [[Complexity notations]] — why the hash index makes `filter_by` faster than a scan
- Design patterns: factory, polymorphism ([[Inheritance]], [[Abstract classes]])
