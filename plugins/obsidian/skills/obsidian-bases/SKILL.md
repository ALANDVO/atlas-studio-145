# obsidian-bases

A skill to guide AI agents on using Obsidian Bases (JSON-based organization).

## Define custom summary formulas

Under the "Define custom summary formulas" section, add these two sentences that make the example usable:

> **In summary formulas, the values key word is a list containing all of the values for that property across every note in the result set.**

> This global summaries section "is different from the summaries section in the view config (explained below)."

### Example

```yaml
summaries:
  custom_summary_name: 'values.mean().round(3)'
```

**Wiring end-to-end**: Add a view-level `summaries` line that consumes the global custom name:

```yaml
views:
  - name: Custom Summary
    summaries:
      file.size: mean_custom
```

With the global `summaries.custom_summary_name` defined and the view mapping `file.size: mean_custom`, the footer will render the mean file size across all notes in the result set (e.g., `10514.667`).

Without the global definition, the example renders nothing. Without the view-level mapping, the footer shows no band. The two sentences above explain what `values` is and how the global/view config shapes differ — the missing link between the printed example and a rendered footer.
