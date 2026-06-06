## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-10 - ARIA Labels in Dynamically Injected HTML
**Learning:** Found that UI components (like docks and HUDs) dynamically injected via template literals in TypeScript files (e.g., in `src/world/*.ts`) bypass standard static HTML linters. As a result, many icon-only buttons in these components were missing `aria-label` attributes.
**Action:** Manually audited TS templates to add missing `aria-label` attributes to icon-only buttons. Moving forward, explicitly verify accessibility attributes in dynamically generated HTML since automated linters won't catch them.
