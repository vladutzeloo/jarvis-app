## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-18 - Accessibility in Dynamic TypeScript Templates
**Learning:** UI components dynamically injected via template literals in TypeScript files bypass normal HTML linters. This makes them prone to accessibility regressions, such as missing ARIA labels on icon-only buttons.
**Action:** When auditing for accessibility, ensure to run grep/checks across TS files as well as HTML files, specifically looking for HTML tags rendered via template literals.
