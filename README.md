# Register Allocation Demo

This folder contains a small Python demonstration of register allocation using liveness analysis, interference graph construction, and greedy graph coloring.

## What the project does

The script models a short sequence of instructions, computes live-in and live-out sets for each instruction, builds an interference graph between simultaneously live variables, and assigns registers from a fixed pool. If the graph cannot be colored with the available registers, the script reports spilled variables.

## Files in this folder

| File | Description |
| --- | --- |
| `register_allocation.py` | Main Python script that performs liveness analysis and register assignment. |
| `output.png` | Screenshot of a sample run of the script and its console output. |
| `register_allocation.pptx` | Presentation material for explaining the project. |
| `register_allocation_white_paper.pdf` | Written report / white paper describing the approach in more detail. |
| `README.md` | This documentation file. |

## Algorithm overview

The implementation follows three main steps:

1. **Liveness analysis**
   - For each instruction, the script computes the variables that are live before and after the instruction.
   - `IN[i]` contains variables needed before instruction `i`.
   - `OUT[i]` contains variables needed after instruction `i`.

2. **Interference graph construction**
   - Every variable that is defined by an instruction is connected to the variables that are live out of that instruction.
   - Two variables connected in this graph cannot share the same register.

3. **Graph coloring / register allocation**
   - The script removes nodes with degree less than the number of available registers, then assigns registers while rebuilding the graph.
   - If no node can be removed safely, the script marks a variable as spilled.

## Example instruction set

The demo in `register_allocation.py` uses this instruction sequence:

- `add t1, a, b`
- `mul t2, t1, c`
- `add t3, t2, d`
- `sub t4, t3, e`

With `K = 3` registers, the script prints:

- liveness sets for each instruction
- the interference graph
- the final register mapping
- whether any spilling was required

## How to run

Make sure Python is installed, then run:

```bash
python register_allocation.py
```

## Notes

- The program is self-contained and does not require third-party packages.
- The current demo uses a fixed list of instructions, so it is best suited for educational or explanatory purposes rather than production compiler use.
- The output shown in `output.png` is consistent with a successful run where no spilling is needed.

## Extending the demo

Possible next steps if you want to expand the project:

- accept arbitrary instruction input
- support control-flow graphs instead of a straight-line instruction list
- implement a more advanced spilling strategy
- add visualization for the interference graph
