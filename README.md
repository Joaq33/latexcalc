# latexcalc

Render and evaluate LaTeX math expressions in the terminal. Supports REPL mode for quick back-to-back calculations.

```bash
uv sync
uv run latexcalc
```

```
› 2(1-5)\times2(2-5)
  expr: 2⋅(-5 + 1)⋅2⋅(-5 + 2)
result: 48

› \frac{1}{2} + \frac{1}{3}
result: 5/6

› q
```

Or one-off: `uv run latexcalc "\frac{1}{2} + \frac{1}{3}"`
