import importlib.util

def test_tadicodec_models_alias_resolvable():
    # Check that spec is discoverable without importing heavy deps
    spec = importlib.util.find_spec(
        'tadicodec.models.tts.tadicodec.inference_tadicodec'
    )
    assert spec is not None, 'Alias path for models was not resolvable'

