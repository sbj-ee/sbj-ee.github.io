---
title: "Sample post: Calculating op-amp gain"
date: 2026-12-31
draft: true
description: "A draft showing the formatting available for blog posts."
tags: ["Electronics", "Circuits"]
---

This is an unpublished sample post. It demonstrates headings, code, mathematics, tables, and tags.

## Non-inverting amplifier

An ideal op-amp with negative feedback keeps its two input voltages nearly equal. If the non-inverting input is \(V_{\mathrm{in}}\), the gain is:

$$
A_v = \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}} = 1 + \frac{R_f}{R_g}
$$

For example, with $R_f = 9\,\mathrm{k\Omega}$ and $R_g = 1\,\mathrm{k\Omega}$, the gain is \(10\).

### Inverting amplifier

The inverting configuration gives a negative gain:

\[
A_v = -\frac{R_f}{R_{\mathrm{in}}}
\]

## Component values

| Configuration | Input or ground resistor | Feedback resistor | Gain |
| --- | ---: | ---: | ---: |
| Non-inverting | 1 kΩ | 9 kΩ | 10 |
| Non-inverting | 2 kΩ | 8 kΩ | 5 |
| Inverting | 1 kΩ | 10 kΩ | −10 |

## Calculating the gain in code

Use inline code such as `non_inverting_gain(9000, 1000)` for short expressions, or a fenced block for longer ones:

```python
def non_inverting_gain(feedback, ground):
    """Return the ideal gain of a non-inverting amplifier."""
    if ground <= 0:
        raise ValueError("ground resistance must be positive")
    return 1 + feedback / ground


print(non_inverting_gain(9000, 1000))
```

## Other formatting

- Write ordinary paragraphs as plain text.
- Use a list when several related items belong together.
- Add tags in the front matter to group posts by topic.

> Check the result against the op-amp's datasheet, including its bandwidth and output voltage limits.
