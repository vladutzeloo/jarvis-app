## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-07 - Dynamic Template Literals Bypass Static Linters
**Learning:** UI components injected via template literals in TypeScript (like HUDs and docks in `src/world/*.ts`) bypass normal static HTML linters. As a result, critical accessibility attributes like `aria-label`s on icon-only buttons are easily missed during development.
**Action:** When working on or reviewing dynamically injected UI, manually audit the template strings for accessibility attributes, especially for non-text interactive elements.
