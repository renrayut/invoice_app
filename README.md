# Demo Invoice App — code-review-graph Test Project

A tiny mock Cambodia invoice app (4 Python files) for testing `code-review-graph`
step by step on Windows.

## Files
- `src/tax.py` — VAT calculation
- `src/invoice.py` — invoice generation (calls tax.py)
- `src/numbering.py` — invoice number generator
- `src/tests_invoice.py` — one test, only covers invoice.py

## Step-by-step

### 0. Prerequisites
- Python 3.10+ installed and on PATH
- `code-review-graph` installed (`pip install code-review-graph`) and working
  (run `code-review-graph --version` to confirm — see earlier PATH fix if needed)

### 1. Unzip this project and initialize git
```powershell
cd path\to\demo-invoice-app
git init
git add -A
git commit -m "initial invoice app skeleton"
```
(git is required — code-review-graph uses git history for change detection)

### 2. Build the graph
```powershell
code-review-graph build
```
Expect output like: `Full build: 4 files, 9 nodes, 12 edges`
This creates a `.code-review-graph\` folder with a local SQLite database.

### 3. Check graph health
```powershell
code-review-graph status
```

### 4. Make a real change
Open `src\tax.py` and change the `calculate_vat` function — e.g. add a
`rounding` parameter, or change the rate. Save it.

### 5. Commit the change
```powershell
git add -A
git commit -m "tweak VAT calculation"
```

### 6. Update the graph incrementally
```powershell
code-review-graph update
```

### 7. Run change impact analysis
```powershell
code-review-graph detect-changes
```
This prints JSON showing: which functions changed, their risk score,
any affected call chains, and any test gaps (functions changed but not
covered by tests — try this after editing `numbering.py`, which has
no test at all, to see the test-gap warning fire).

### 8. Visualize the graph
```powershell
code-review-graph visualize
```
Then open `.code-review-graph\graph.html` in a browser — interactive
node/edge map of the whole project.

### 9. Connect it to your AI assistant
```powershell
code-review-graph install --platform claude-code
```
(swap `claude-code` for `cursor`, `codex`, `copilot`, etc. as needed)
Restart your editor, then ask your assistant inside this project:
> "What's the blast radius if I change calculate_vat?"

It should answer using the graph instead of reading every file.

## Suggested experiments
- Edit `tax.py` (used by invoice.py) vs. `numbering.py` (used by nothing else)
  and compare risk scores / affected flows between the two.
- Add a second function to `tax.py` that calls `calculate_vat`, rebuild,
  and watch the edge count grow — this simulates how blast radius spreads
  as your real app grows.
- Try `code-review-graph detect-changes` on an *uncommitted* change vs. a
  *committed* one — behavior differs since it diffs against git history.
