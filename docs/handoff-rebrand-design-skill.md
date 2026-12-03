# Handoff: build the rebrand design skill + restyle the creator guide

Paste everything below into a Claude Code session on Ilan's Mac. The session needs to be on the monday network or VPN, with Chrome available.

---

You're working for Ilan Manassen, Senior Communications Manager at monday. Reply to him in short Hebrew; write all deliverables in English.

## Goal
1. Build a **private Claude skill** that captures the new monday visual identity, for the rebrand launching **January 11, 2027**.
2. Use it to restyle the rebrand creator guide.

The rebrand is **confidential until 11.01.2027**:
- Keep everything local or in Ilan's own Drive.
- Don't commit brand tokens or logos to any shared or public repo.
- Don't send anything to anyone.

## Sources (read them in Chrome, with Ilan's own sign-in)
- **Brand tokens studio (internal):** https://bigbrain.me/studio/brand-tokens#home/gallery
  - Use its export or copy option if it has one (JSON or CSS). Otherwise read the colour, type, spacing, radius, logo and illustration pages and record the exact values.
- **Brand guidelines site:** https://monday.com/brand-guidelines
  - It is password-protected. Ilan types the password himself in the browser. Never ask for it in chat and never store it.
- **Rebrand messaging (Google Doc):** 15JA2AZzw59YsCZ-7lV1q-d6gwmDxkxgbVS4xjgw40xk ("monday rebrand messaging"). It covers the concept: connection, optimism, retro-futurism, the logo's connected line. It also has the Do's & Don'ts on naming and wording.
- **Creator guide v2 (Google Doc to restyle):** 1jm2qWERCdNx-uKyxcQnjCLZ86CWm5LtaPR6ASDKuTKw ("The new era of monday: Creator Guide").
  - Its structure copies the earlier guide, 1skAKW83K-HkdukfbGMFEDoYhKfa8XyI9ftvOKd1oTFI ("monday AI workspace — Creator Guide v4").
  - The HTML source is in the repo: `reports/creator-brief-rebrand-2027.html`.
- **The current-brand skill, for reference only:** `monday-presentation-design`. It uses Poppins and #6164ff, i.e. the old brand. Don't reuse its values unless the new tokens say so.

## Step 1: Capture the brand (verified values only)
Record what the sources actually show. Never guess a value; mark anything you couldn't find as `[missing]`.
- **Logo:** the files (SVG/PNG), the light and dark versions, clear space, minimum size, and the don'ts.
- **Colour:** primary, secondary and neutrals, with hex/RGB, their roles (background, text, accent) and usage ratios if given.
- **Typography:** the families and where to get them (Google Fonts, or licensed and installed locally), weights, the type scale and line heights.
- **Shape and space:** radius, spacing scale, grid, stroke and line style (the "connected line" motif).
- **Imagery and illustration:** style rules, and any patterns or retro-futurist elements.
- **Tone:** the voice lines from the messaging doc.

## Step 2: Build the skill
Location: `~/.claude/skills/monday-rebrand-design/`. Keep it local and private, not in the BrieFing repo.

Files:
- `SKILL.md`:
  - A frontmatter description saying when to use it: anything visual for the rebrand (docs, one-pagers, social visuals, slides, creator materials).
  - The rules in short, scannable form.
  - A hard line at the top: "Confidential until 11.01.2027. Don't use in anything published or sent outside monday before launch without Ilan's OK."
- `tokens.css`: CSS custom properties for colour, type, radius and spacing, plus light and dark.
- `tokens.json`: the same values, machine-readable.
- `assets/`: the logo files, if the studio allows download.
- `examples/one-pager.html`: a sample page that uses the tokens, so the look can be checked at a glance.

Validate: render `examples/one-pager.html` in Chrome, screenshot it, and compare it with the brand studio side by side. Fix any differences.

## Step 3: Restyle the creator guide
- Apply the skill to `reports/creator-brief-rebrand-2027.html`: fonts, colours, the logo on the cover, and section headers in the new style.
- Keep the content, structure and the `[Ilan: …]` notes exactly as they are.
- Produce two outputs:
  - A styled HTML file, `reports/creator-brief-rebrand-2027-styled.html`, kept local.
  - A PDF of it.
- Upload the PDF to Ilan's Drive as "The new era of monday: Creator Guide (CONFIDENTIAL, styled draft)". Leave it private and share it with no one.

## Rules
- Write it "monday", lowercase. From launch it's monday, not monday.com.
- Never CC, tag or share with Yuval Apeloig.
- No financial numbers (e.g. AI ARR) in any creator material.
- Read-only on boards, Slack and Gmail. This task sends nothing.
- If the brand studio or the guidelines site can't be read, stop and tell Ilan exactly what's blocked. Don't fill gaps from memory.

## When done, tell Ilan (Hebrew, short)
- The skill path, and what's in it.
- Which values were found and which are `[missing]`.
- Links to the styled PDF and to the sample screenshot.
