import pathlib; print(pathlib.Path(__file__).with_name("one-liner.txt").read_text(encoding="utf-8").strip())
