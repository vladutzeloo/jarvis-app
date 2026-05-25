## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.
## 2024-12-04 - Dynamic UI Elements Lack Built-in HTML Linting
**Learning:** UI components like HUDs (e.g., `audio-hud.ts`) are often rendered via template strings inserted using `innerHTML`. This bypasses standard HTML linting tools that would normally flag missing ARIA attributes or labels.
**Action:** When working on dynamic UI components in TypeScript files, manually audit all interactive elements (buttons, inputs) to ensure they have appropriate `aria-label`, `aria-labelledby`, and correct programmatic focus management since automated tools may not catch these omissions.
