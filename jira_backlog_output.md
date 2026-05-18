
# Epic: System-Wide Dark Mode
**Description:** As a user, I want to use the app in dark mode so that it reduces eye strain in low-light environments.

## Story 1: Dark Mode Toggle in Settings
**Description:** As a user, I want a toggle in the settings menu to manually switch between light and dark themes.
**Acceptance Criteria:**
- **Given** the user is on the Settings page, **When** they look at the Display section, **Then** they see a "Dark Mode" toggle switch.
- **Given** the user flips the toggle to "On", **When** the action registers, **Then** the app UI immediately shifts to the dark color palette without restarting.

## Story 2: Persist Theme Preference
**Description:** As a user, I want the app to remember my theme choice the next time I open it.
**Acceptance Criteria:**
- **Given** the user has set the app to Dark Mode, **When** they close and reopen the app, **Then** the app loads directly into Dark Mode.
