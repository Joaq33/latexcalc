# latexcalc

Evaluate LaTeX math expressions directly from the terminal.

## Installation

```bash
uv sync
```

## Usage

**Inline:**
```bash
uv run latexcalc "2(1-5)\times2(2-5)\times2(3-5)"
```

**Interactive prompt:**
```bash
uv run latexcalc
Expression: \frac{1}{2} + \frac{1}{3}
```

**Example output:**
```
  expr: 2⋅(-5 + 1)⋅2⋅(-5 + 2)⋅2⋅(-5 + 3)
result: 192
```

## Supports

- Arithmetic: `+`, `-`, `\times`, `\div`, `\frac{}{}`
- Powers: `x^{2}`, `x^{n}`
- Roots: `\sqrt{x}`, `\sqrt[n]{x}`
- Greek letters: `\alpha`, `\beta`, `\pi`, etc.
- Trig functions: `\sin`, `\cos`, `\tan`, etc.
- Limits, sums, integrals and more via SymPy

## Requirements

- Python 3.8+
- [uv](https://docs.astral.sh/uv/)
