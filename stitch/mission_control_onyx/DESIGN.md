```markdown
# Design System Strategy: Mission Critical High-Density

## 1. Overview & Creative North Star
**Creative North Star: "The Tactical Command"**

This design system is built for the high-stakes, rapid-response environment of production scheduling. Moving away from consumer-grade "soft" interfaces, we are leaning into a **Tactical Brutalism** aesthetic. The goal is to transform a scheduling tool into a high-performance instrument.

We break the "standard template" look through **Intentional Density** and **Tonal Depth**. Instead of using whitespace to create luxury, we use precision and mathematical rhythm. The interface should feel like an integrated piece of hardware—a mission control deck where information is prioritized through luminosity and layering rather than decorative separation.

---

## 2. Colors & Surface Architecture

The palette is rooted in deep obsidian tones, designed to reduce eye strain during long-duration coordination.

### Color Roles
- **Core Neutrals:**
  - `background`: `#0D0D0D` (The Base Void)
  - `surface_container_lowest`: `#1A1A1A` (Primary work surfaces)
  - `surface_container_high`: `#242424` (Elevated modals/panels)
  - `outline_variant`: `#2E2E2E` (For "Ghost Borders" only)

- **The Functional Accents (The "Lume" System):**
  - **Camera (Type A):** `primary_container` (#7B5EA7)
  - **Audio (Type B):** `secondary_container` (#5B8DD9)
  - **Lighting (Type C):** `tertiary_container` (#C47FA0)
  - **Production (Type D):** `#D4A843` (Custom Utility Yellow)
  - **Conflict/Alert:** `error` (#E05252)

### The "No-Line" Rule
Traditional 1px borders are strictly prohibited for defining layout sections. Boundaries must be established through **Tonal Stepping**. A sidebar should not be "bordered"; it should be a `surface_container_low` slab sitting adjacent to a `background` workspace. 

### Glassmorphism & Depth
For floating HUD elements or tooltips, use `surface_container_highest` with a **20px Backdrop Blur**. This creates a "frosted lens" effect that allows the underlying schedule density to remain visible while focusing the user on the active task.

---

## 3. Typography: High-Density Inter
We utilize **Inter** for its neutral, neo-grotesque technicality. In a mission control environment, typography is data.

- **Display & Headlines:** Use `headline-sm` (1.5rem) for major module headers. Keep tracking tight (-0.02em) to maintain a "contained" look.
- **Data Points:** `label-md` (0.75rem) is the workhorse. Use **Semi-Bold** for crew names and **Medium** for timestamps.
- **The Mono-Effect:** While we use Inter, for numeric scheduling data, utilize the `tabular-nums` CSS property to ensure vertical alignment of digits, mimicking a monospace readout without losing legibility.

---

## 4. Elevation & Depth: The Layering Principle

In this system, height is indicated by **Luminance**, not shadows.

- **Stacking:** Place `surface_container_low` objects on top of `background`. If a third level is needed (e.g., a fly-out menu), use `surface_container_high`. 
- **Ambient Shadows:** Shadows are reserved for floating mission-critical alerts. Use a very wide blur (40px+) at 8% opacity using the `on_surface` color. This feels like an organic glow rather than a heavy drop shadow.
- **The "Ghost Border" Fallback:** If high-density data requires visual separation, use a 1px border with `outline_variant` at **15% opacity**. It should be felt, not seen.

---

## 5. Components & Interaction Patterns

### Crew Cards & Schedule Blocks
- **Construction:** Use the functional accent color at **25-35% opacity** for the background fill.
- **The Signature Edge:** Every colored block must have a **2px solid 100% opacity left border** of its respective accent color. This acts as the primary visual identifier.
- **Corner Radius:** Fixed at **6px** (`md` scale) for all containers to maintain a sharp, engineered feel.

### Buttons (Tactical Triggers)
- **Primary:** `primary_container` (#7B5EA7) with `on_primary` (#f6ebff) text. No gradients.
- **Secondary:** Surface-tier backgrounds with a `Ghost Border` (15% opacity).
- **Interactive States:** On hover, increase the opacity of the background fill by 10%. Avoid "lifting" animations; use color shifts to simulate electronic feedback.

### Input Fields
- **Default:** `surface_container_lowest` with a 1px `Ghost Border`.
- **Focus:** Transition the border to 100% opacity of the `secondary` (#a8c8ff) token.

### Data Lists
- **The Divider Rule:** Forbid the use of horizontal divider lines. Use `12px` of vertical spacing or alternating `surface` and `surface_container_low` backgrounds for row separation.

---

## 6. Do’s and Don’ts

### Do:
- **Prioritize Density:** It is better to have more information visible at once than to have "breathing room."
- **Use Color Purposefully:** Color only exists to categorize crew types or signal errors. Never use accent colors for purely decorative reasons.
- **Maintain Sharpness:** Ensure all icons (2px stroke) and borders are pixel-perfect to the grid.

### Don't:
- **Don't use Gradients:** This system is built on "Flat Data." Gradients introduce a soft, consumer feel that undermines the tactical intent.
- **Don't use Round Corners:** Never exceed the `6px` radius. Circular "pill" buttons are strictly prohibited.
- **Don't use Pure White:** Use `on_surface` (#e5e2e1) for text. Pure `#FFFFFF` causes vibration against the `#0D0D0D` background.

---

## 7. Custom Component Suggestion: "The Conflict HUD"
A dedicated persistent footer or top-bar that utilizes the **Red (#E05252)** accent. It should be styled as a `surface_container_highest` glass element with a 2px top border in Red, displaying a high-density ticker of current scheduling overlaps. It represents the "Critical Path" of the mission control system.```