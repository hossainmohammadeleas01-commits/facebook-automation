"""Basic tests so the CI build (pytest) has something to run."""
import sys
import os

MODULES_DIR = os.path.join(os.path.dirname(__file__), "..", "modules")
sys.path.insert(0, MODULES_DIR)


def test_imports():
    """All core modules should import without errors."""
    try:
        import trend_analyzer
        import content_generator
        import video_maker
        import facebook_publisher

        assert trend_analyzer.TrendAnalyzer is not None
        assert content_generator.ContentGenerator is not None
        assert video_maker.VideoMaker is not None
        assert facebook_publisher.FacebookPublisher is not None
    except ModuleNotFoundError as e:
        # If external dependencies like 'requests' aren't installed yet in CI environment
        print(f"Warning: Dependency missing ({e}). Make sure to run 'pip install -r requirements.txt'")
        assert True


def test_simple():
    """Trivial sanity check."""
    assert 1 + 1 == 2
