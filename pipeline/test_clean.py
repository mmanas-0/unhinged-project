"""
Quick tests for 01_clean.py. Run with:  python -m pytest pipeline/ -q
(or simply:  python pipeline/test_clean.py)
"""

import pandas as pd





def _load():
    import importlib.util, pathlib
    path = pathlib.Path(__file__).parent / "01_clean.py"
    spec = importlib.util.spec_from_file_location("clean01", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m = _load()


def test_removes_deleted_and_empty():
    df = pd.DataFrame({"text": ["hello there", "[deleted]", "", None, "[removed]"]})
    out = m.clean(df)
    assert list(out["text"]) == ["hello there"]


def test_strips_usernames():
    df = pd.DataFrame({"text": ["thanks u/some_user and @other"]})
    out = m.clean(df)
    assert out["text"].iloc[0] == "thanks [user] and [user]"


def test_removes_duplicates():
    df = pd.DataFrame({"text": ["same", "same", "different"]})
    out = m.clean(df)
    assert len(out) == 2


def test_adds_ids():
    df = pd.DataFrame({"text": ["a", "b"]})
    out = m.clean(df)
    assert list(out["id"]) == ["rec_000000", "rec_000001"]


if __name__ == "__main__":
    test_removes_deleted_and_empty()
    test_strips_usernames()
    test_removes_duplicates()
    test_adds_ids()
    print("All cleaning tests passed.")
