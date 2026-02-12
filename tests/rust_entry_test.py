from impactmind import _rust_entry


def test_rust_entry():
    assert _rust_entry() == "ImpactMind v1.4.0"
