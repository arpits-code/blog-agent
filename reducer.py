import re
from pathlib import Path

from state import State

OUTPUT_DIR = Path("blogs")


def reducer_node(state: State) -> dict:
    plan = state["plan"]

    # sort the sections by task id, then keep only the text
    ordered_sections = [md for _, md in sorted(state["sections"], key=lambda x: x[0])]
    body = "\n\n".join(ordered_sections).strip()
    final_md = f"# {plan.blog_title}\n\n{body}\n"

    # make a safe file name (Windows does not allow : ? " etc.)
    safe_title = re.sub(r'[\\/:*?"<>|]', "", plan.blog_title).strip()
    OUTPUT_DIR.mkdir(exist_ok=True)
    (OUTPUT_DIR / f"{safe_title}.md").write_text(final_md, encoding="utf-8")

    return {"final": final_md}