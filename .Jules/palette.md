## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.
## 2024-06-14 - Dynamically injected TS templates bypass HTML linters
**Learning:** UI components in src/world/*.ts are dynamically injected via template literals. This means they bypass standard HTML linters, which can result in missing ARIA attributes (like aria-label for icon-only buttons) remaining undetected.
**Action:** Always manually audit and maintain HTML attributes directly within these TS templates for proper accessibility when working with dynamically injected components.
