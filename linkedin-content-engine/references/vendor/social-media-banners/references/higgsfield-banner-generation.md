# Higgsfield CLI for Banner Generation

## Binary location

The Higgsfield CLI binary is at `~/.local/bin/hf` (not on PATH by default). Always call with the full path or add `~/.local/bin` to PATH first.

```bash
~/.local/bin/hf account status   # check auth + credits
~/.local/bin/hf generate create gpt_image_2 --prompt "..." --aspect_ratio 4:3 --resolution 2k --wait --json
```

## No-sudo installation

The official install script requires sudo. When sudo is unavailable or non-interactive, install to a user-local path:

```bash
mkdir -p ~/.local/bin
# Find the latest release URL from https://github.com/higgsfield-ai/cli/releases/latest
# Pattern: hf_{version}_{os}_{arch}.tar.gz
curl -fsSL -o /tmp/hf.tar.gz "https://github.com/higgsfield-ai/cli/releases/download/v1.1.10/hf_1.1.10_darwin_arm64.tar.gz"
tar -xzf /tmp/hf.tar.gz -C ~/.local/bin
chmod +x ~/.local/bin/hf
```

For other platforms, replace `darwin_arm64` with the appropriate OS/arch (e.g., `linux_amd64`).

## Image generation command

```bash
~/.local/bin/hf generate create gpt_image_2 \
  --prompt "Ultra-realistic dark cinematic scene. [description]" \
  --aspect_ratio 4:3 \
  --resolution 2k \
  --wait \
  --json
```

Key flags:
- `--aspect_ratio 4:3` — GPT Image 2 supports 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3. No 5:4 option. Generate at 4:3 and composite into a 5:4 HTML frame.
- `--resolution 2k` — high fidelity output
- `--wait` — blocks until the job completes (use `--wait-timeout 20m` for longer runs)
- `--json` — returns structured JSON instead of plain text

## Parsing `--json` output

The `--json` flag returns a JSON array. The result URL is at `data[0].result_url`:

```bash
# Foreground: parse and print just the URL
~/.local/bin/hf generate create gpt_image_2 --prompt "..." --aspect_ratio 4:3 --resolution 2k --wait --json 2>&1 | \
  python3 -c "import sys,json; d=json.load(sys.stdin); print(d[0]['result_url'] if isinstance(d,list) and d else 'NO URL')"
```

When running in background (`terminal(background=true, notify_on_complete=true)`):
1. The process returns a `session_id` immediately
2. Poll with `process(action='poll', session_id=...)` or `process(action='wait', session_id=...)`
3. The full JSON is in the process `output` field
4. Parse the `result_url` from the JSON

## Transient network errors (retry pattern)

`Error: request failed (no response received)` and empty JSON array output (`[]`) are transient network-level failures. The job was never submitted. This is NOT an auth or validation problem.

**Retry pattern:**
1. Retry the same command up to 3 times with a 30-second delay between attempts
2. Check the output: empty `[]` or error string = failure; populated array with `result_url` = success
3. If all 3 retries fail, the API is down. Fall back to HTML composite only
4. Do NOT re-authenticate for this error. `higgsfield account status` will still show valid auth

This is different from:
- `Timeout after 10m` — job submitted but slow (bump `--wait-timeout`)
- `HTTP 429` — rate limited (back off)
- `Session expired` — auth issue (re-login)

## Parallel generation

To generate multiple images in parallel, launch each as a separate background terminal process:

```
# Launch 3 background processes
terminal(background=true, command="~/.local/bin/hf generate create gpt_image_2 --prompt '...' --aspect_ratio 4:3 --resolution 2k --wait --json")
terminal(background=true, command="~/.local/bin/hf generate create gpt_image_2 --prompt '...' --aspect_ratio 4:3 --resolution 2k --wait --json")
terminal(background=true, command="~/.local/bin/hf generate create gpt_image_2 --prompt '...' --aspect_ratio 4:3 --resolution 2k --wait --json")
```

Each returns a `session_id`. Poll all three, download each `result_url`, and composite into HTML frames.

## Prompt design for banner mock-ups

Design from the CORE CONCEPT of the content, not from a template. The prompt must specify:

1. **Visual style:** dark cinematic, dark dashboard, handwritten notebook, editorial guide, etc.
2. **Content elements:** what objects/text should appear (but note: AI models often garble text, so specify "no readable text" when the HTML frame will provide the text)
3. **Composition:** one dominant element, centered, with generous dark space
4. **Mood:** minimal, punchy, scroll-stopping, ultra-realistic
5. **Color palette:** dark background (#0a0e13), accent colors

**Effective prompt pattern:**
```
Ultra-realistic dark cinematic scene. [ONE dominant visual metaphor].
Near-black background #0a0e13. [Specific details of the element].
Minimal, punchy, scroll-stopping. [Lighting/mood notes].
No text overlay, no dashboard, no charts. Photorealistic, high fidelity.
4:3 landscape composition with generous dark space.
```

**Examples of strong visual metaphors:**
- Creative fatigue -> ad card cracking and shattering like glass
- 10 workflows -> handwritten checklist on dark wooden desk with pen and coffee
- Marketing department -> holographic org chart made of glowing green lines
- Open-sourced vault -> glowing search bar with constellation of connected dots
- Premium landing pages -> laptop floating in dark space with glowing screen

**Avoid:** generic dashboards with metric cards, generic terminals with code, generic infographics with icons. These look like AI slop.
