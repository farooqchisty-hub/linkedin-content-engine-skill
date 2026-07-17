# Generated Visual Invariant QA

Use this after generating the unbranded source raster and again after compositing the final banner.

## Before generation

Translate the creative concept into testable visual requirements:

- Exact object count
- Exact arrangement or grid
- Required state of each object
- Required empty or blocked region
- Physical contact points
- Continuous versus separate objects
- Entry, exit, and turn behavior for paths
- Materials, gravity, reflections, and shadows
- Forbidden text, logos, UI, colors, or extra objects

Do not rely on broad adjectives such as "premium" or "realistic" as acceptance criteria.

## Pixel inspection

1. Count every required object individually.
2. Trace any cord, ribbon, chain, loop, pipe, or path from one endpoint to the other.
3. Confirm that all required bends and connections are visible, not implied outside the frame.
4. Check that repeated objects are genuinely distinct where the brief requires variation.
5. Inspect corners, contact points, cast shadows, reflections, and occlusion order.
6. Search for accidental letters, numbers, logos, labels, watermarks, or fake interface fragments.
7. Decide whether the defect is compositional or structural.

## Salvage versus rejection

A crop may salvage:

- Irrelevant edge clutter
- Excess negative space
- A harmless object outside the intended 5:4 safe region

A crop cannot salvage:

- Wrong object count
- Disconnected objects that must be continuous
- Missing turns or contact points
- Duplicated subjects
- Impossible shadows or geometry
- Required content hidden outside the frame
- Fake or unreadable text inside the subject

Reject structural failures before investing time in HTML compositing or uploads.

## Efficient regeneration

When the composition is strong but one structural invariant fails, prefer an image edit using the completed generation as the reference. Tell the model what must remain unchanged, identify the single failed mechanism, and describe the replacement in traceable physical terms.

For continuity, specify the entire route explicitly. Example:

- One unbroken cord enters at the top-left.
- It crosses the first row left to right.
- A visible connected U-turn carries it to the second row.
- It crosses right to left.
- A second visible connected U-turn carries it to the third row.
- It crosses left to right and exits.
- Every segment and both U-turns remain visible.

After regeneration, repeat the complete invariant audit. Do not assume an edit fixed only the requested defect without introducing another one.
