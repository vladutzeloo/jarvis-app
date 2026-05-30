## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-09 - Accessible Dynamically Injected UI Components
**Learning:** Some UI components, such as HUDs and docks in `src/world/*.ts`, are dynamically injected into the DOM using template literals in TypeScript. Because standard HTML linters bypass these files, accessibility issues like missing `aria-label` attributes on icon-only buttons can easily slip through.
**Action:** When updating or reviewing dynamically injected UI code, manually audit the template strings for accessibility standards, such as ensuring all interactive elements have proper `aria-label`s.
