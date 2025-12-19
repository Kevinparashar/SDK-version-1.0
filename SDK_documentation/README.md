# SDK_documentation — Parent/Child Documentation (Category-Based)

This `SDK_documentation/` folder is the **documentation hub** for this SDK. It uses a **parent → child** strategy where:
- **Parent**: a documentation category folder (Introduction, Installation, API Reference, Usage Examples, Testing, Troubleshooting)
- **Child**: files inside that category folder (and any supporting images/docs)

Every documentation file is written to answer (where applicable):
- WHY
- WHAT
- HOW
- STEPS
- APPROACH
- COMMON ERRORS / ERROR
- SOLUTIONS / SOLUTION
- ERROR HANDLING (AI/DB/API/general)

---

## How to read this documentation (recommended order)

1. `SDK_documentation/README.md` (this file)
2. `SDK_documentation/Introduction/introduction.txt`
3. `SDK_documentation/Installation/installation_guide.md`
4. `SDK_documentation/API Reference/api_overview.txt`
5. `SDK_documentation/Usage Examples/usage_examples.md`
6. `SDK_documentation/Testing/testing_guide.txt`
7. `SDK_documentation/Troubleshooting/troubleshooting_guide.md`

---

## Folder map (parent → child)

### Parent: `Introduction/`
Purpose: what this SDK is, who it’s for, and how to read it.

### Parent: `Installation/`
Purpose: how to set up the environment, dependencies, DB, and “first run” validation.

### Parent: `API Reference/`
Purpose: the SDK’s “public surface” (classes/methods/modules) and how they should be used.

### Parent: `Usage Examples/`
Purpose: common usage flows and patterns (conceptual, no code in docs).

### Parent: `Testing/`
Purpose: unit vs integration testing strategy, test approach, and typical failures.

### Parent: `Troubleshooting/`
Purpose: common issues and root-cause resolution guidance across AI/Python/DB/API/NATS/cloud.

---

## Images and non-text files

Some documents reference images for clarity. In this environment, we generate **SVG diagrams** (text-based images).
If a `.png/.jpg/.pdf` file is requested, a small placeholder file will explain how to export/convert from the SVG/text sources.



