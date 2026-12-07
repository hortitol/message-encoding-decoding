# Message Encoding and Decoding

A Python implementation of **message encoding and decoding** using two different methods: grille-based encoding and binary-tree pattern-based encoding. The program also supports message storage and management through a command-based interface.

## Overview

This project was developed as part of **Programació i Algorísmia 2 (PA2)** at the Universitat Politècnica de Catalunya (UPC). Its main purpose is to implement and manage different techniques for encoding and decoding messages.

The project includes two encoding methods:

- **Grille-Based Encoding (`Reixeta`):** Uses a square grille with holes and its four possible rotations (0°, 90°, 180° and 270°) to rearrange message characters. Messages are processed in blocks of (n^2) characters, where (n) is the grille dimension. If the last block is incomplete, it is padded with spaces.
- **Pattern-Based Encoding (`Patro`):** Uses a binary-tree pattern to generate a numerical mosaic, which is applied to message characters using modular arithmetic. Messages are processed in blocks of a configurable size. The same pattern-based operation can also be used to decode messages.

The program also provides functionality to store, list and delete messages, as well as to create and manage grilles and patterns.

> **Language Note:** Although this README and the repository structure are in English, the source code, comments, CLI commands/outputs, and the full technical report (`report.pdf`) are written primarily in **Catalan**.

## Authors

- [**Uriel Gil Palma**](https://github.com/urielopp)
- **Hugo Ortí Toledo**

## Repository Structure

```text
message-encoding-decoding/
├── src/
│   ├── arbre_binari.py       # Binary tree data structure and traversal operations
│   ├── contenidor.py         # Containers for messages, grilles and patterns
│   ├── patro.py              # Binary-tree pattern encoding and decoding
│   ├── program.py             # Main program and command-based interface
│   └── reixeta.py             # Grille validation, encoding and decoding
├── tests/
│   ├── inputs/
│   │   ├── sample.inp         # First test input
│   │   └── sample_UH.inp      # Additional test input
│   └── expected/
│       ├── sample.cor         # Expected output for sample.inp
│       └── sample_UH.cor      # Expected output for sample_UH.inp
├── report.pdf
└── README.md
```

## Requirements & Data

### Software & Libraries

- **Python 3.x**
- [**pytokr**](https://pypi.org/project/pytokr/) (used for token-by-token input reading)

Install the required dependency via `pip`:

```bash
pip install pytokr
```

### Data

No external datasets are required. The repository includes two input files and their corresponding expected outputs in the `tests/` directory.

- `sample.inp` and `sample.cor`
- `sample_UH.inp` and `sample_UH.cor`

The project report, containing implementation details, design decisions and testing information, is available in `report.pdf`.

## Usage

All `.py` files must remain in the same directory (`src/`) because the modules use internal imports.

Run the program from the repository root directory using standard input redirection:

```bash
# Run the first test
python3 src/program.py < tests/inputs/sample.inp

# Run the additional test
python3 src/program.py < tests/inputs/sample_UH.inp
```

The program reads commands and initial data from standard input and writes its results to standard output.

## Tests

Each input file has a corresponding expected output file in `tests/expected/`.

To run the first test and compare the generated output with the expected result:

```bash
python3 src/program.py < tests/inputs/sample.inp > output.cor
diff -u tests/expected/sample.cor output.cor
```

To run the additional test:

```bash
python3 src/program.py < tests/inputs/sample_UH.inp > output_UH.cor
diff -u tests/expected/sample_UH.cor output_UH.cor
```

If `diff` produces no output, the generated output matches the expected output.

## Available Commands

The program supports the following commands and their respective abbreviations:

| Command                        | Abbreviation | Description                               |
| ------------------------------ | ------------ | ----------------------------------------- |
| `nou_missatge`                 | `nm`         | Adds a new message.                       |
| `nova_reixeta`                 | `nr`         | Creates and stores a new grille.          |
| `nou_patro`                    | `np`         | Creates and stores a new pattern.         |
| `esborra_missatge`             | `em`         | Deletes a stored message.                 |
| `llista_missatges`             | `lm`         | Lists stored messages.                    |
| `llista_reixetes`              | `lr`         | Lists stored grilles.                     |
| `llista_patrons`               | `lp`         | Lists stored patterns.                    |
| `codifica_amb_reixeta`         | `cr`         | Encodes a message using a grille.         |
| `codifica_amb_reixeta_guardat` | `crg`        | Encodes a stored message using a grille.  |
| `decodifica_amb_reixeta`       | `dr`         | Decodes a message using a grille.         |
| `codifica_amb_patro`           | `cp`         | Encodes a message using a pattern.        |
| `codifica_amb_patro_guardat`   | `cpg`        | Encodes a stored message using a pattern. |
| `decodifica_amb_patro`         | `dp`         | Decodes a message using a pattern.        |
| `fi`                           | —            | Exits the program.                        |

## Report

The `report.pdf` file is the full technical report, which describes the implementation of the grille and pattern classes, the design decisions, and the difficulties encountered during development.
