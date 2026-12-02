# 🏃 PacingQuest Landing Page

> Suivez vos symptômes à votre rythme — a daily symptom journal for iPhone

**Website:** [pacing.quest](https://pacing.quest)

Landing page for **Pacing Quest**, a free iPhone journal that helps people who practice pacing keep track of their days: fatigue, activities, symptoms, sleep and crashes.

---

## 🎯 About Pacing Quest

Pacing Quest is designed for people managing their energy day to day, for example with:
- 🦠 **Long COVID** (Covid long)
- 😴 **ME/CFS** (Myalgic Encephalomyelitis / Chronic Fatigue Syndrome)
- 🔋 **Post-Exertional Malaise** (PEM) and crashes
- 🧠 **Brain fog**, chronic pain and other energy-limiting conditions

It is a **personal tracking tool**: it does not diagnose anything and does not give medical advice.

---

## ✨ Features (available today)

Source of truth: the App Store listing, the [CGU](src/pages/cgu.md) and the app screenshots. Every product fact shown on the site lives in [`src/data/pacing-quest.js`](src/data/pacing-quest.js).

- **Daily check-in**: "weather of the day" (sunny / mixed / stormy), fatigue from 1 to 10
- **Activities**: intensity of mental, physical and emotional activities
- **Symptoms, sleep & crashes**
- **Personal journal** with sorting, search and mood analysis (v1.2)
- **Trends & charts** up to 12 months
- **Daily reminder** notification (v1.1)
- **CSV export**

### 🔒 Privacy
- No account needed
- Data stored on the iPhone, no remote server (see CGU)
- App Store privacy label: "Data Not Collected"

Not available today: Android, Apple Watch, Apple Health integration.

---

## 🛠️ Tech Stack

- **Astro** (static output) + **Tailwind CSS 4**
- Self-hosted fonts via **Fontsource** (Nunito, a single rounded and legible family), no third-party requests
- Minimal JavaScript (`public/scripts/animations.js`, progressive enhancement)

---

## 🚀 Development

```bash
npm install
npm run dev       # dev server
npm run build     # production build in dist/
npm run preview   # serve dist/
```

### Updating content
- Release notes, FAQ, links (App Store, Ko-fi, contact): `src/data/pacing-quest.js`
- App screenshots: `src/assets/app/*.webp` (full-resolution iPhone captures, 1206×2622). Astro generates the responsive WebP sizes at build time through `astro:assets`, and `src/components/pemflow/Phone.astro` draws the iPhone frame in CSS around them.
- Social image: edit `scripts/og-image.html`, render it at 1200×630 with a Chromium browser (command in the file header) and save the JPEG to `public/images/pacingquest/og-pacing-quest.jpg`.

### Refreshing the screenshots
The captures come from the iOS simulator (iPhone 17 Pro, French, light + dark) with realistic demo data, never real health data:
1. `python3 scripts/make-demo-csv.py demo.csv` generates 180 days of plausible entries (a few overexertion → crash episodes, a slowly improving fatigue trend, short journal notes).
2. Import it with the app's own "Importer / Exporter vos données" screen, set the status bar with `xcrun simctl status_bar <udid> override --time 9:41 --batteryState discharging --batteryLevel 100`, then capture with `xcrun simctl io <udid> screenshot`.
3. Convert the PNGs to WebP into `src/assets/app/` (same file names) and rebuild.

### ⚠️ Deployment
Netlify builds and publishes the site from its Git integration, with the build settings and headers in `netlify.toml`. **Every push to `main` goes live** on pacing.quest. Whether other branches and pull requests get preview deploys depends on the Netlify site settings, not on this repo.

---

## 💬 About the Creator

Built by **Anthony Da Cruz** ([anthony-dacruz.com](https://anthony-dacruz.com)), an independent developer who lives with Long COVID.

## 📧 Contact

Questions or feedback? [me@anthony-dacruz.com](mailto:me@anthony-dacruz.com)

---

*"La santé, c'est privé."*
