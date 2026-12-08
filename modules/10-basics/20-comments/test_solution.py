import re

TODO = re.compile(r"#\s*TODO\b:?\s*(?P<note>.*)")


def test():
    with open("solution.py") as file:
        lines = [line.strip() for line in file if line.strip()]
    assert len(lines) == 1, (
        f"The file must contain one comment line, found {len(lines)}"
    )
    comment = lines[0]
    match = TODO.fullmatch(comment)
    assert match, (
        f"{comment!r} is not a TODO comment. Start it with # TODO: and add a note"
    )
    assert match["note"], "Add a note after # TODO: saying what is left to do"
    print(comment)
