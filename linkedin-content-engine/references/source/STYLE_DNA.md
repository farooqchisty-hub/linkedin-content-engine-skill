# Style DNA — extracted from 19 reference posts (scraped 2026-07-05)

Source: `corpus.md` + `raw_posts.json`. Engagement-weighted: patterns below are drawn most heavily
from the top comment-getters — Adriaan Dekker (3,033), Ivan Falco (2,120), Manzar Khokhar (1,914),
Yuzzy Itaba (1,829), Michel Lieben (1,218), Nicolas Keller (1,204), Hannah Weng (1,141).

## The canonical structure (in order)
1. **Hook — 1–2 lines, one of 5 proven types:**
   - **Bold claim/news:** "Claude can now run your paid ad campaigns." / "IT'S OFFICIAL: X just killed the UGC workflow."
   - **Credibility number:** "After managing over $2M on ad spend through Claude Code." / "Our Head of Growth runs $300K/mo in Ads from his terminal."
   - **Borrowed authority:** "Anthropic just dropped The Media Buyer's Guide. 28 pages. Free. Good, actually." (top post — 3,033 comments)
   - **I built X:** "I built a Claude skill that makes Vox-style ads." + immediate outcome: "One product in. A finished animated ad out."
   - **Out-of-the-loop:** "If you're out of the loop on Claude, here's 10 skills for performance marketers."
2. **The old painful way** — 2–4 lines: "Find a creator. Send a brief. Wait a week. Get one video back. Hope it performs."
3. **The turn** — "So I built / So I connected X to Y…"
4. **The inventory** — the load-bearing section. Numbered/arrowed list of named components:
   `skill-name → what it does, with a concrete threshold` ("$20+ spend, zero conversions", "frequency above 3.0, CTR sliding"). Slash-command names (`/pmax-audit`) read as real software.
5. **How it works** — 3–4 arrow steps, always ending in "plain English / no code / no API keys."
6. **Results** — specific: "CPA cut 57%", "6X ROAS", "weeks → same afternoon."
7. **The honest line** (differentiator, Keller/Ignacio signature): "The AI does the work. You keep the judgment." Highest-quality posts include a caveat; pure-hype ones read scammier and do relatively worse per follower.
8. **Gated CTA** — numbered: 1️⃣ Like 2️⃣ Comment "WORD" 3️⃣ Connect so I can send it. Trigger word = one caps word tied to topic (AUDIT, VOX, ROAS, UGC, SLIDES, HOOKS).
9. **P.S.** — "Repost for priority access 🔖" (adds a second free-distribution loop).

## Micro-patterns
- **Length:** 200–290 words wins. (Top 5 by comments: 207–284 words.) Ignacio's 424-word essay = worst performer.
- **"No X. No Y. No Z." triads** everywhere: "No Canva. No designer back-and-forth. No generic AI slop."
- **Numbers in the first 3 lines** — count of skills (21, 12, 10, 7), $/spend, hours invested ("300+ hours went into building this"), time compression ("30 seconds, not 45 minutes").
- **Money framing:** "The audit a senior PPC would charge you $2K for."
- **Short lines, hard returns** — almost no paragraph over 2 lines.
- **The enemy** is always the same: agencies, retainers, dashboards, tab-switching, waiting a week.
- Emojis: sparse and functional (👇 1️⃣ ♻️ 🔖). Adriaan (top post) uses hashtags; most don't.

## What drives comments (ranked by evidence)
1. **Giftability of a named, countable asset** — "all 21 skills", "the 50-hook library". Countable > vague ("the guide").
2. **Trigger word + connect requirement** — connect-gate inflates comments AND builds the DM channel.
3. **Specificity of thresholds** — "$20+ spend, 0 conversions" reads like real operator knowledge.
4. **Borrowed authority / newsjacking** — riding an Anthropic/Higgsfield launch beat pure self-promo (Adriaan #1, "BREAKING: Higgsfield Hooks launched").
5. **Repost ask** as P.S. — the top posts all have one.

## Rules for our drafts
- 200–280 words. Hook types rotated across the week; never two "I built" hooks back-to-back.
- Always: one concrete inventory list (4–10 named items with thresholds), one "no X no Y no Z" triad, one honest-caveat line, numbered gated CTA with unique trigger word, P.S. repost line.
- Claims discipline (org rule): we never invent spend/ROAS numbers. Our credibility numbers come from what we can truthfully say (MagicFit usage data, hours built, counts of items in the asset). If we don't have a number, use time-compression framing instead.
- MagicFit slots into the "how it works" step as the creative-generation stage — named naturally, the way these posts name Higgsfield/Arcads/FAL. The heavy plug stays in the DM.
- Discovery filter for scraping (validated): comment-gated posts in this niche pull 300–3,000 comments; raise `min_comments` bar to 150 for "viral" classification.
