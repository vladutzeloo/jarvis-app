## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-09 - Accessible Dynamically Injected UI Components
**Learning:** Discovered that UI components (like docks and HUDs) dynamically injected via template literals in TypeScript files (e.g., in `src/world/*.ts`) bypass standard HTML linters. This means they are prone to missing accessibility attributes, such as `aria-label` for icon-only buttons or inputs.
**Action:** Always manually audit and add required accessibility attributes (like `aria-label`) directly within the TypeScript template strings when building or updating dynamically injected UI components, rather than relying on automated HTML linting.
