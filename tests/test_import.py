def test_import_version():
    import tadicodec
    assert hasattr(tadicodec, "__version__")
    assert isinstance(tadicodec.__version__, str)

