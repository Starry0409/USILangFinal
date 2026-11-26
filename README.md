# USILang Final Project

## 1. Project Overview

This project combines PA1 through PA10 into one working USILang system. It also includes a new language feature, error testing, and performance measurements.

## 2. Architecture

```text
Source Code
     |
     v
Lexer (Tokens)
     |
     v
Parser (AST)
     |
     v
Symbol Table (Name Checking)
     |
     v
Evaluator
     |
     v
Results
```

The symbol table stores variable names and declaration lines. The runtime environment stores values using Cells. Declarations create new Cells, and assignments update existing Cells.

PA5–PA10 features are tested through Python APIs.

## 3. Running the Project

Python 3 is required. No additional packages are needed.

Open PowerShell in the project folder and run:

```powershell
python run_event.py examples/event.txt
python run_event.py examples/event_five.txt
python run_event.py examples/extended.txt
```

Results:

| Example | Groups | Attendees |
|---|---:|---:|
| event.txt | 3 | 15 |
| event_five.txt | 5 | 23 |
| extended.txt | 3 | 11 |

## 4. Language Extension

The new feature is `twice(expr)`. It evaluates an expression once and doubles its value.

Example:

```text
let x = twice(2 + 3);
```

Result: `x = 10`

Modified files:

- `usilang.bnf`: Added the grammar rule.
- `lexer.py`: Added the TWICE keyword.
- `parser.py`: Added the Twice AST node.
- `symtable.py`: Checks variables inside the expression.
- `parameters.py`: Calculates the result.

Test command:

```powershell
python test_extended_parser.py
```

Result: PASS.

## 5. Verification Tests

```powershell
python validate_bnf.py usilang.bnf
python test_lexer.py
python test_parser.py
python test_symtable.py
python test_scope_resolver.py
python test_frames.py
python test_parameters.py
python test_dispatcher.py
python test_gc.py
python test_channels.py
python test_core_smoke.py
python test_extended_parser.py
python test_negative_cases.py
```

To run all verification tests:

```powershell
powershell -ExecutionPolicy Bypass -File verify_all.ps1
```

### Final Verification Status

All original PA1–PA6 verification scripts have been added to the project. The PA7 test was restored from the original PDF.

The core pipeline, language extension, negative cases, garbage collector, and channel tests passed successfully.

The terminal verification results are saved in `final_verification.txt`.

## 6. Negative Case Testing

| Test | Stage | Expected Error | Result |
|---|---|---|---|
| Invalid token | Lexer | LexError | PASS |
| Invalid syntax | Parser | ParseError | PASS |
| Undeclared variable | Name checking | SemanticError | PASS |
| Duplicate declaration | Name checking | SemanticError | PASS |
| Division by zero | Evaluation | ZeroDivisionError | PASS |
| Malformed twice expression | Parser | ParseError | PASS |
| Incorrect twice arguments | Parser | ParseError | PASS |
| Wrong parameter count | Runtime | ValueError | PASS |
| Undefined method | Dispatcher | AttributeError | PASS |

Valid programs return exit code 0. Invalid programs return a nonzero exit code.

## 7. Performance Measurements

Testing environment:

- Operating system: Windows
- Python version: 3.14.3
- Input: 10,001 statements
- Input size: 300,015 characters
- Measurement tool: `perf_counter()`

### Pipeline Performance

```powershell
python benchmark.py
```

| Stage | Time |
|---|---:|
| Lexer | 192.215 ms |
| Parser | 82.566 ms |
| Name checking | 16.430 ms |
| Evaluation | 32.669 ms |
| Total | 323.880 ms |

The lexer was the slowest stage. It used about 59.3% of the total time because it reads the source code and creates tokens. Improving the lexer could make this workload run faster.

### Garbage Collector Performance

```powershell
python benchmark_heap.py
```

| Measurement | Result |
|---|---:|
| Peak live objects | 10,000 |
| Objects after release | 0 |
| Retained cycle objects | 2 |

All normal objects were released successfully. Two objects remained because they referenced each other. Their reference counts never reached zero.

### Channel Performance

```powershell
python benchmark_channels.py
```

| Measurement | Result |
|---|---:|
| Capacity | 100 |
| Messages | 10,000 |
| Consumers | 1 |
| Elapsed time | 0.042559 seconds |
| Throughput | 234,965.17 messages/second |
| Remaining live objects | 0 |

All messages were transferred successfully. No heap objects remained after the test. The consumer releases each reference after receiving and processing the message.</Writing