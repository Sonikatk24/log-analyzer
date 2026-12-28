# Log Analyzer

> Summarizes log levels and frequent errors.

## Features

- Summarizes log levels and frequent errors
- Built-in demo and a unit test
- No external packages

## Project structure

```text
log-analyzer/
├── main.py
├── tests/test_main.py
└── results/
```

## How to run

```bash
python main.py
python -m unittest discover -s tests
```

## Results

![Program output](results/output-screenshot.png)

```text
ERROR  3
INFO   2
WARN   1
Top error: database timeout
```

## License

MIT
