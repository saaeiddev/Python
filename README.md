# Python Universe — Amir Saeid Dehghan

An interactive 3D Python portfolio and searchable source-code library.

**Live website:** https://saaeiddev.github.io/Python/

## Explore the archive

The site presents the original Python coursework as topic-based collections. Browse by category, search project names and imported libraries, open a collection, switch between its Python files, and view, copy, download or open the raw source.

## Original coursework

The archive is maintained in [saaeiddev/python-course-projects](https://github.com/saaeiddev/python-course-projects). The import workflow downloads the original RAR, extracts the course folders into `projects/`, and builds the browser catalogue at `data/projects.json`.

## Refresh the catalogue

Open **Actions → Import and catalogue Python coursework → Run workflow**. The workflow re-imports the RAR, removes IDE/cache folders, classifies source files by their actual code and imports, and updates the project catalogue.

The categoriser groups related scripts by their original course folder and topic. The original lesson folder names are retained so that the learning sequence remains traceable.

## Security

Literal credentials found in source files (for example, hard-coded database passwords or API tokens) are replaced with `[REDACTED]` before the code is copied into this public repository and embedded in the catalogue. Add real credentials through environment variables or a local secrets manager when running a project.

## Repository structure

- `index.html` — responsive 3D neon interface and source-code viewer
- `projects/` — extracted coursework source files
- `scripts/build_catalog.py` — topic detection, secret masking and catalogue builder
- `data/projects.json` — searchable browser data, including source code
- `project-catalog.json` — lightweight project manifest

## Publishing

GitHub Pages is configured for the `main` branch at the repository root.

© AMIR SAEID DEHGHAN
