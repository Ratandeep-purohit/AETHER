# BURNOUT-X: UI/UX & Wireframes

## Design Language: "Futuristic Command Center"
-   **Palette**: Deep Void Black (`#0a0a0a`), Neon Cyan (`#00f0ff`) for health, Warning Amber (`#ffaa00`), Critical Crimson (`#ff003c`).
-   **Typography**: `Inter` or `Space Grotesk`. Monospaced numbers for data.
-   **Texture**: Glassmorphism with thin borders (1px) and very subtle outer glows.

## 1. Landing Page
-   **Hero**: Text "PREDICTING THE UNSEEN" fades in.
-   **Background**: A slowly rotating 3D mesh or particle flow representing "neural activity".
-   **CTA**: "Analyze Risk" (Glowing Button).

## 2. Main Dashboard (The "Cockpit")
-   **Left Sidebar**: Navigation (Dashboard, History, Settings). Collapsible.
-   **Center Stage**: 
    -   *Risk Gauge*: A circular progress ring. 0-40 (Green), 40-70 (Yellow), 70-100 (Red). The needle has inertia/damping physics.
    -   *Trend Graph*: A line chart with a "confidence interval" shaded area.
-   **Right Panel (Insights)**:
    -   *Top Generators*: List of factors (Sleep, Work, etc.) sorted by SHAP contribution.
    -   *Live Feed*: "New data point received: GitHub push at 2:00 AM (Risk Indication)".

## 3. Interaction Design
-   **Hover**: Elements lift (scale 1.02) and glow brighter.
-   **Loading**: Not a spinner. A "Analysis" progress bar with "Scanning biometric data..." code-like text.
-   **Transitions**: Page elements stagger in (Framer Motion `staggerChildren`).
