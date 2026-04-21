#!/usr/bin/env python3
"""
The Daily Reflection Tree — Agent (Part B)
Loads reflection-tree.json and walks the employee through a deterministic
conversation. No LLM calls at runtime. Fully deterministic.
"""

import json
import os
import sys
import time
from pathlib import Path


def load_tree(path: str) -> dict:
    with open(path, "r") as f:
        data = json.load(f)
    nodes = {node["id"]: node for node in data["nodes"]}
    return nodes, data["meta"]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def slow_print(text: str, delay: float = 0.025):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def interpolate(text: str, state: dict) -> str:
    """Replace {node_id.answer} and {axis.dominant} placeholders with real values."""
    import re
    # {NODE_ID.answer}
    for match in re.findall(r"\{(\w+)\.answer\}", text):
        val = state["answers"].get(match, "—")
        text = text.replace(f"{{{match}.answer}}", val)
    # {axis1.dominant}, {axis2.dominant}, {axis3.dominant}
    for axis in ["axis1", "axis2", "axis3"]:
        dom = state["signals"].get(axis, {})
        if dom:
            dominant = max(dom, key=dom.get)
        else:
            dominant = "mixed"
        text = text.replace(f"{{{axis}.dominant}}", dominant)
    return text


def get_dominant(state: dict, axis: str) -> str:
    dom = state["signals"].get(axis, {})
    if not dom:
        return "mixed"
    return max(dom, key=dom.get)


def record_signal(state: dict, signal: str):
    if not signal:
        return
    axis, pole = signal.split(":")
    if axis not in state["signals"]:
        state["signals"][axis] = {}
    state["signals"][axis][pole] = state["signals"][axis].get(pole, 0) + 1


def resolve_decision(node: dict, state: dict) -> str:
    """Evaluate routing rules and return the next node ID."""
    rules = node["options"]
    for rule in rules:
        condition, target = rule.split(":")
        # axis signal routing: axis1.dominant=internal
        if ".dominant=" in condition:
            axis_part, val = condition.split("=")
            axis = axis_part.split(".")[0]
            dominant = get_dominant(state, axis)
            if dominant == val or f"|{val}|" in f"|{dominant}|":
                return target
        # answer routing: answer=A|B
        elif condition.startswith("answer="):
            values = condition[len("answer="):].split("|")
            # look at the parent question's answer
            parent_id = node["parentId"]
            answer = state["answers"].get(parent_id, "")
            if answer in values:
                return target
    return None


def build_summary(node: dict, state: dict) -> str:
    templates = node.get("summaryTemplates", {})
    text = node["text"]

    for axis_key in ["axis1", "axis2", "axis3"]:
        dom = get_dominant(state, axis_key)
        axis_templates = templates.get(axis_key, {})
        summary_line = axis_templates.get(dom, "")
        text = text.replace(f"{{{axis_key}.summary}}", summary_line)

    return interpolate(text, state)


def render_node(node: dict, state: dict, nodes: dict) -> str | None:
    """Render the node. Returns next node ID or None if waiting for input."""
    ntype = node["type"]
    text = interpolate(node.get("text") or "", state)

    if ntype == "start":
        print("\n" + "─" * 60)
        slow_print(f"\n{text}\n")
        input("  [ Press Enter to begin ] ")
        return node.get("target")

    elif ntype == "question":
        print("\n" + "─" * 60)
        slow_print(f"\n  {text}\n")
        options = node["options"]
        for i, opt in enumerate(options, 1):
            print(f"    {i}. {opt}")
        print()
        while True:
            raw = input("  Your choice (enter number): ").strip()
            if raw.isdigit() and 1 <= int(raw) <= len(options):
                chosen = options[int(raw) - 1]
                state["answers"][node["id"]] = chosen
                if node.get("signal"):
                    record_signal(state, node["signal"])
                return None  # handled by tree walker

    elif ntype == "decision":
        return resolve_decision(node, state)

    elif ntype == "reflection":
        print("\n" + "─" * 60)
        print()
        slow_print(f"  ✦  {text}\n", delay=0.018)
        input("  [ Continue ] ")
        return node.get("target")

    elif ntype == "bridge":
        print("\n" + "─" * 60)
        print()
        slow_print(f"  ──  {text}\n", delay=0.015)
        time.sleep(0.8)
        return node.get("target")

    elif ntype == "summary":
        print("\n" + "═" * 60)
        slow_print("\n  YOUR REFLECTION FOR TODAY\n", delay=0.03)
        summary = build_summary(node, state)
        slow_print(f"{summary}\n", delay=0.018)
        input("  [ Continue ] ")
        return node.get("target")

    elif ntype == "end":
        print("\n" + "─" * 60)
        slow_print(f"\n  {text}\n")
        print("─" * 60 + "\n")
        return None

    return None


def find_next_after_question(node: dict, nodes: dict, state: dict) -> str:
    """After a question is answered, find the next node.
    First check explicit target, then decision child, then any child."""
    if node.get("target"):
        return node["target"]
    for candidate in nodes.values():
        if candidate["parentId"] == node["id"]:
            if candidate["type"] == "decision":
                return candidate["id"]
    # No decision child — look for any child
    for candidate in nodes.values():
        if candidate["parentId"] == node["id"]:
            return candidate["id"]
    return None


def walk_tree(nodes: dict):
    state = {
        "answers": {},
        "signals": {}
    }

    current_id = "START"

    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(f"[Error] Node '{current_id}' not found in tree.")
            break

        result = render_node(node, state, nodes)

        if node["type"] == "question":
            # After question answered, find next node
            next_id = find_next_after_question(node, nodes, state)
            current_id = next_id
        elif result is not None:
            current_id = result
        else:
            current_id = None


def main():
    script_dir = Path(__file__).parent
    tree_path = script_dir.parent / "tree" / "reflection-tree.json"

    if not tree_path.exists():
        print(f"Error: Tree file not found at {tree_path}")
        sys.exit(1)

    nodes, meta = load_tree(str(tree_path))

    clear()
    print("\n" + "═" * 60)
    print(f"  {meta['title'].upper()}")
    print(f"  {meta['description'][:60]}...")
    print("═" * 60)

    walk_tree(nodes)


if __name__ == "__main__":
    main()
