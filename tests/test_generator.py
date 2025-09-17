import json
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import mod_generator


def test_slugify_basic():
    assert mod_generator.slugify("My Mod!") == "my_mod"
    assert mod_generator.slugify("  spooky-night  ") == "spooky-night"
    assert mod_generator.slugify("!!!") == "mod"


def test_local_assistant_deterministic():
    metadata = mod_generator.ModMetadata(mod_name="Test", mod_id="test_mod", package="com.example.test")
    assistant = mod_generator.LocalCreativeAssistant()
    blueprint = assistant.design_mod("creepy caves", metadata)
    again = assistant.design_mod("creepy caves", metadata)

    assert blueprint.tagline == again.tagline
    assert [f.name for f in blueprint.features] == [f.name for f in again.features]


def test_project_generation(tmp_path: Path):
    metadata = mod_generator.ModMetadata(mod_name="Test Mod", mod_id="test_mod", package="com.example.test")
    blueprint = mod_generator.LocalCreativeAssistant().design_mod("", metadata)
    output = tmp_path / "test_mod"
    mod_generator.create_mod_project(metadata, blueprint, "", output, force=False)

    main_class = output / "src" / "main" / "java" / Path("com/example/test") / f"{metadata.root_class}.java"
    assert main_class.exists()
    mods_toml = output / "src" / "main" / "resources" / "META-INF" / "mods.toml"
    assert mods_toml.exists()
    blueprint_file = output / "blueprint.json"
    data = json.loads(blueprint_file.read_text(encoding="utf-8"))
    assert data["tagline"]
    assert len(data["features"]) >= 1
