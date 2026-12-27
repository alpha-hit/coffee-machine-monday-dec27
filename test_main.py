import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def test_length_and_single_line():
    assert 1 <= len(main.LINE) <= 160
    assert "\n" not in main.LINE and "\r" not in main.LINE
    assert main.LINE.strip() == main.LINE


def test_machine_voice_twist():
    low = main.LINE.lower()
    assert "6:58" in low
    assert "friday's grounds" in low
    assert "tiny funeral" in low
    assert low.endswith("one drip at a time.")


def test_validate_rejects_bad():
    for bad in ("", "x" * 161, "a\nb", " padded "):
        try:
            main.validate(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("validate accepted %r" % bad)


def test_write_entry():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            path = main.write_entry(main.LINE)
            assert path == os.path.join(tmp, "entry.txt")
            with open(path, encoding="utf-8") as fh:
                assert fh.read() == main.LINE + "\n"
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]


if __name__ == "__main__":
    test_length_and_single_line()
    test_machine_voice_twist()
    test_validate_rejects_bad()
    test_write_entry()
    print("all tests passed; line length:", len(main.LINE))
