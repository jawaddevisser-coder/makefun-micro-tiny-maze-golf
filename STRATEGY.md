# Strategy

Rows are joined with `#` separators and padded with a wall row above and below, so flat index offsets `+-1`, `+-(C+1)` can never wrap around an edge. BFS expands a frontier set one level at a time; a visited set stops re-expansion, so each cell is processed once. The answer is the level where `E` first appears, or `-1` when the frontier empties (`d*(e in s)or-1`). Input/output dirs come from `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` with `/input`/`/output` fallback for the server grader.
