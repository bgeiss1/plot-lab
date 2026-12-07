#!/usr/bin/env python3
"""Build the canonical brand.css by lifting the shared rules out of Plot Lab verbatim.

Plot Lab is the reference. Rather than retype its declarations and risk drifting from it,
this reads plot-lab/css/style.css, keeps the rules that are not Plot-Lab-specific, and adds
one alias block so the other four sites' own token names resolve to CSU values.

Kept: the token block, base element rules, the green header, the nav bar, the green footer,
page layout, cards, buttons, tables and tags.
Left behind in Plot Lab: lesson cards, the Python editor, the output pane and the question
widgets, none of which the other sites have.
"""
import re, sys

import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)  # the folder holding all five repositories
SRC = "plot-lab/css/style.css"
SITES = ["linux-practice", "gromacs-visualizer", "rfd4-visualizer", "bindcraft-visualizer"]
OUT = "plot-lab/tools/brand.generated.css"
css = open(SRC).read()

# split into (selector, body) at top level, keeping @media blocks whole
rules, i, n = [], 0, len(css)
while i < n:
    if css[i] == "/" and css[i+1:i+2] == "*":
        j = css.index("*/", i) + 2
        rules.append(("//comment", css[i:j])); i = j; continue
    if css[i].isspace(): i += 1; continue
    if css[i] == "@":
        depth, j = 0, i
        while j < n:
            if css[j] == "{": depth += 1
            elif css[j] == "}":
                depth -= 1
                if depth == 0: j += 1; break
            j += 1
        rules.append(("@" + css[i:css.index("{", i)].strip(), css[i:j])); i = j; continue
    k = css.index("{", i); j = css.index("}", k) + 1
    rules.append((css[i:k].strip(), css[i:j])); i = j

KEEP_EXACT = {
 ":root", "*", "[hidden]", "html, body", "body", "code, .mono, pre", "code",
 "h1, h2, h3", "h1, h2", "h1", "h2", "h3", "p", "a", "button", ":focus-visible",
 ".muted", ".small", ".eyebrow", ".label",
 ".top", ".top-inner", ".top a", ".signature", ".signature img", ".signature img.wide",
 ".sig-text", ".divider", ".identifier", ".identifier .brand-name", ".identifier .brand-sub",
 ".lessonbar", ".lessonbar-inner", ".lessonbar .label", ".tools", ".tool", ".tool:hover",
 ".tool.done", ".tool.on",
 ".page", ".intro", ".prose", ".prose ul, .prose ol", ".prose pre", ".prose pre code",
 ".prose table", ".prose th, .prose td", ".card",
 ".btn", ".btn:hover", ".btn.primary", ".btn.primary:hover", ".btn.ghost", ".btn.small",
 ".btn:disabled", ".linkish",
 ".grid", ".grid th, .grid td", ".grid th", ".tag", ".tag.real", ".tag.example",
 ".foot", ".foot-inner", ".foot a", ".foot .wordmark img", ".foot .wordmark .sig-text",
 ".foot p",
 "@@media (max-width: 640px)",
}
out = ["""/* MIP 662 practice sites: the shared Colorado State University brand layer.

   GENERATED. Do not hand-edit. Rebuilt by plot-lab/tools/mkbrand.py, which lifts these
   rules verbatim out of plot-lab/css/style.css so that every site stays identical to Plot
   Lab, which is the reference implementation. Edit Plot Lab, then regenerate.

   Brand sourcing is Plot Lab's, reproduced here: brand.colostate.edu/web-guidelines,
   /color and /typography, read 2026-11-17. CSU Green header and footer, colours only from
   the brand palette, text only in the pairings the brand's accessibility chart approves,
   Poppins for body and Bodoni Moda for large headings. Light only, because the approved
   pairings are defined on light backgrounds.

   Load this BEFORE the site's own stylesheet. */
"""]
kept = 0
for sel, text in rules:
    key = ("@" + sel) if sel.startswith("@") else sel
    if sel == "//comment":
        continue
    if key in KEEP_EXACT or sel in KEEP_EXACT:
        out.append(text.strip()); kept += 1

out.append("""
/* ---------------------------------------------------------------- aliases
   The four other sites were each built on their own token names. These map those names onto
   the CSU palette above, so their layout rules need no editing and keep working.

   Dark panes: Plot Lab keeps code panes near black with its accent colours on top, which is
   what .editor does there. Terminals and molecular viewers follow the same rule here, so
   --term-bg is black rather than CSU Green. The colours used as text on those dark panes are
   chosen for contrast on black and are outside the brand's approved pairings chart, which
   covers text on white. */
:root {
  /* linux-practice */
  --f-display: var(--font-display);
  --f-body: var(--font-body);
  --f-mono: var(--font-mono);
  --good: var(--ok);
  --good-soft: var(--tan);
  --amber: var(--orange);
  --star: var(--csu-gold);
  --term-bg: var(--term);
  --term-dim: var(--term-green-dim);
  --term-ok: var(--term-green-bright);
  --term-err: var(--red);
  --term-prompt: var(--term-green-bright);
  --term-path: var(--term-fg);
  --term-dir: var(--term-green-bright);
  /* bindcraft-visualizer */
  --font-head: var(--font-display);
  --glow: none;
  --glow-sm: none;
  --term-accent: var(--orange);
  --term-line: var(--gray);
  /* the categorical swatch palette the viewers use, remapped to brand hues that stay
     distinguishable from one another */
  --sw-teal: var(--slate);
  --sw-amber: var(--orange);
  --sw-grey: var(--black80);
  --sw-red: var(--red);
  --sw-purple: var(--purple);
  --sw-green: var(--oval-green);
}

/* ---------------------------------------------------------------- terminals
   Every terminal or command-line readout is classic phosphor green on black: the shell
   panes, command boxes, captured program output and example commands. --term and --term-fg
   come from Plot Lab's token block. Inside a terminal the swatch and muted tokens are
   redirected to greens, so a site rule that colours a prompt or a dim line with them stays
   green there and keeps its own colour everywhere else. Errors stay red and warnings
   orange, because those colours carry meaning. `html` in the selector outranks the site's
   own rule for the same element, which loads after this file. */
html :is(.term, .terminal, pre.term, .cmd, .bd-cmd, .live-pre, .try-cmd) {
  --sw-teal: var(--term-green-bright);
  --muted: var(--term-green-dim);
  --term-accent: var(--term-green-bright);
  background: var(--term);
  color: var(--term-fg);
}
/* The molecular viewers share the --term tokens but are not terminals: they keep CSU Green
   with white text. */
html :is(.cmd, .term) .ghost { color: var(--term-fg); border-color: var(--term-fg); }
html .viewer-wrap {
  --term: var(--csu-green);
  --term-fg: #ffffff;
  --muted: #e3e8e4;
  --term-dim: #e3e8e4;
  --line: rgba(255, 255, 255, 0.3);
  --term-line: rgba(255, 255, 255, 0.3);
  color: #ffffff;
}
html .viewer-wrap .chip[aria-pressed="true"] {
  background: var(--csu-gold);
  border-color: var(--csu-gold);
  color: var(--csu-green);
}

/* ---------------------------------------------------------------- readable tints
   Plot Lab's --ok-soft is a dark fill meant for white text, but these sites use the
   *-soft tokens as pale tints under dark text, so here they are pale. Measured contrast of
   the text the sites put on each, by WCAG 2 relative luminance: --ok on --ok-soft 6.1,
   --warn on --warn-soft 5.2. Red text on white is darkened to 6.0, because the brand red is
   for marks and borders and is 3.2 against white. */
:root {
  --ok-soft: #dcebe4;
  --warn-soft: #f4ebdf;
  --bad-text: #b03a24;
}
html :is(.note.bad, .aln-out.bad) { color: var(--bad-text); }
html .cmd-hint { color: #a8541a; }
html .cmd .cmd-hint { color: var(--orange); }

/* Players sit both inside the green viewers and on the white page, so they take the colour
   of whatever they sit on, and their buttons are solid CSU Green with white text. */
html .player { color: inherit; }
html .player button {
  background: var(--csu-green);
  border-color: var(--csu-green);
  color: #ffffff;
}
html .viewer-wrap .player button { border-color: rgba(255, 255, 255, 0.6); }
""")
open(OUT, "w").write("\n".join(out) + "\n")
for s in SITES:
    open(s + "/css/brand.css", "w").write("\n".join(out) + "\n")
print("wrote css/brand.css in", ", ".join(SITES))
print("kept %d of %d rules -> %s" % (kept, len(rules), OUT))
defined = set(re.findall(r"(--[a-z0-9-]+)\s*:", open(OUT).read()))
print("tokens defined: %d" % len(defined))
for f in ["linux-practice/css/app.css", "gromacs-visualizer/css/style.css",
          "rfd4-visualizer/css/style.css", "bindcraft-visualizer/css/style.css"]:
    used = set(re.findall(r"var\((--[a-z0-9-]+)", open(f).read()))
    miss = sorted(used - defined)
    print("  %-40s unresolved: %s" % (f, miss or "none"))
