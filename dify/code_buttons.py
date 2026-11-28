import re
import html
from datetime import datetime, timedelta

_TIME = re.compile(r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(?:\.\d+)?Z")
_ROW = re.compile(r"^・\s*(.+?)\s*/\s*(.+?)\s*/\s*key=([0-9A-Fa-f-]{36})\s*/\s*(.+?)\s*$")
_HEAD = re.compile(r"^対象:\s*(.+?)\s*/\s*(.+?)\s*/\s*key=([0-9A-Fa-f-]{36})\s*/\s*(.+?)\s*$")


def main(text: str) -> dict:
    def to_jst(m):
        dt = datetime(*map(int, m.groups())) + timedelta(hours=9)
        return dt.strftime("%Y-%m-%d %H:%M:%S")

    out = []
    for line in text.splitlines():
        s = line.strip()
        m = _ROW.match(s)
        if m:
            name, t, key, state = m.groups()
            label = f"{name} / {_TIME.sub(to_jst, t)} / …{key[-6:]} / {state}"
            out.append(f'<button data-message="JobKey {key} のログを見せて">{html.escape(label)}</button>')
            continue
        m = _HEAD.match(s)
        if m:
            name, t, key, state = m.groups()
            out.append(f"対象: {name} / {_TIME.sub(to_jst, t)} / …{key[-6:]} / {state}")
            continue
        out.append(_TIME.sub(to_jst, line))
    return {"result": "\n".join(out)}
