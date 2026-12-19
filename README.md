# The Lopsided Loaf

An entry for the make.fun bounty "One Image: A Friendly Robot Trying to
Bake Bread": a tiny flour-dusted kitchen robot, chef hat slipping, leaning
hard against the weight of a sourdough loaf that ballooned on one side and
sagged flat on the other — and beaming about it anyway.

- `entry.png` — the finished 1024x1024 picture.
- `PROMPT.md` — the prompt the artwork was created from.
- `finish.py` — local finishing step: converts the generated source to
  the gated PNG (1024x1024, at most 1 MiB).
- `main.ts` — what the scoring machine runs: Node standard library only,
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, creating the
  output folder if needed and never removing it.
