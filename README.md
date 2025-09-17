# AI powered Minecraft Forge 1.20.1 mod generator

This repository provides a Python command line interface that scaffolds a
Forge 1.20.1 mod project.  It combines a deterministic offline "pseudo AI"
with optional OpenAI integration to brainstorm feature ideas that are then
materialised into a ready-to-build mod skeleton.

## Quick start

```bash
python mod_generator.py ./MyHorrorMod \
  --mod-name "From the Terror" \
  --description "Minimal horror themed toolkit" \
  --author "Votre Nom" \
  --prompt "Un mod de survie horrifique rempli de rituels et d'artefacts"
```

The command above creates a folder containing:

* Gradle configuration (`build.gradle`, `settings.gradle`, `gradle.properties`).
* A main mod class and an items registry ready for Forge 1.20.1.
* Resource placeholders (mods.toml, language file, crafting recipe, item model).
* A `blueprint.json` capturing the AI-crafted summary and feature list.

Open the generated project in an IDE, run `gradlew runClient` and start
customising the contents.

## Optional OpenAI support

If you have access to an OpenAI compatible API, set the `OPENAI_API_KEY`
environment variable and pass `--use-openai` to replace the offline
assistant with a live model.

```bash
export OPENAI_API_KEY="sk-..."
python mod_generator.py ./MyAIForgeMod \
  --mod-name "Chuchotements Obscurs" \
  --use-openai \
  --prompt "Incorpore des fantômes qui hantent les couloirs d'un manoir"
```

When network calls fail, the tool automatically falls back to the local
assistant so you never lose the ability to scaffold a project.

## Development

Run the unit tests with:

```bash
pytest
```

The tests cover the deterministic behaviour of the local AI assistant and the
core filesystem layout produced by the generator.
