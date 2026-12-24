# Week 2 hints for the gate: read this only AFTER the timer

- **merge_totals:** Copy a first, then loop over b.items() and use .get(key, 0).
- **longest_run:** Remember the previous item and the current run length. Reset the run to 1 when the item changes.
- **safe_average:** Put only the float(...) line inside try. Check for an empty list before you divide.
