import pytest
from nexus_lm.audio.tts_stack import AudioSynthesisStack

def test_tts_initialization():
    tts = AudioSynthesisStack("vibevoice")
    assert not tts.is_initialized

    with pytest.raises(RuntimeError):
        tts.synthesize("test")

    tts.initialize()
    assert tts.is_initialized

def test_tts_synthesis():
    tts = AudioSynthesisStack("kokoro")
    tts.initialize()
    audio = tts.synthesize("Hello World", voice_id="v1", style_id="dramatic")
    assert audio.startswith(b"[kokoro|v1|dramatic]")

def test_node_mapping():
    tts = AudioSynthesisStack()
    tts.initialize()

    tts.set_node_voice("node123", "narrator_deep")
    tts.set_node_style("node123", "suspenseful")

    # Node with mappings
    audio_mapped = tts.synthesize_node("node123", "The story begins.")
    assert b"narrator_deep" in audio_mapped
    assert b"suspenseful" in audio_mapped

    # Node without mappings gets defaults
    audio_unmapped = tts.synthesize_node("node999", "A normal day.")
    assert b"default" in audio_unmapped
    assert b"neutral" in audio_unmapped
