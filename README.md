# Caltech AI Alignment Website

This is the website for the Caltech AI Alignment (CAIA) student group, built with [Astro](https://astro.build).

## 🚀 Adding & Updating Content

You can update the website content by modifying the JSON files in `src/data/`. No coding knowledge is required for these updates.

### 1. Speaker Series
To add a new speaker, edit `src/data/speakers.json`.
Add a new entry to the list:
```json
{
  "name": "Speaker Name",
  "affiliation": "Organization/University",
  "topic": "Title of Talk",
  "date": "YYYY-MM-DD"
}
```

### 2. Research Projects
To add a new research project, edit `src/data/research.json`.
Add a new entry:
```json
{
  "title": "Project Title",
  "description": "Brief description of the project...",
  "status": "Ongoing"
}
```

### 3. Reading Group
To add a new paper to the reading group archive, edit `src/data/reading-group.json`.
Add a new entry:
```json
{
  "title": "Paper Title",
  "authors": "Author Names",
  "link": "https://arxiv.org/...",
  "topic": "Topic (e.g., Interpretability)",
  "date": "YYYY-MM-DD"
}
```

## 🛠 Development Commands

All commands are run from the root of the project:

| Command       | Action                                      |
| :------------ | :------------------------------------------ |
| `bun install` | Installs dependencies                       |
| `bun dev`     | Starts local dev server at `localhost:4321` |
| `bun build`   | Build your production site to `./dist/`     |
| `bun preview` | Preview your build locally                  |

## 📁 Project Structure

```text
/
├── public/             # Static assets (favicon, etc.)
├── src/
│   ├── components/     # Reusable UI components (Navbar, Carousel, etc.)
│   ├── data/           # Data files for site content (JSON)
│   ├── layouts/        # Page layouts
│   ├── pages/          # Website pages
│   └── styles/         # Global CSS styles
└── package.json
```
