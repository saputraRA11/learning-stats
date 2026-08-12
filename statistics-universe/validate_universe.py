#!/usr/bin/env python3
"""Validate IDs, prerequisites, required world sections, and local Markdown links."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
WORLD_DIR = ROOT / "worlds"
ROW_RE = re.compile(
    r"^\|\s*([A-Z][A-Z0-9]*-\d{3})\s*\|\s*"
    r"(ANCHOR|MAIN|ADV|EXPLORE)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|$"
)
ID_RE = re.compile(r"\b[A-Z][A-Z0-9]*-\d{3}\b")
LINK_RE = re.compile(r"\[[^]]*]\(([^)]+\.md(?:#[^)]+)?)\)")
REQUIRED_SECTIONS = (
    "## World goal",
    "## Required",
    "## Boss quest",
    "## Required evidence",
    "## Unlock",
)


def main() -> int:
    errors: list[str] = []
    nodes: dict[str, tuple[Path, str, str, str, str]] = {}
    world_counts: dict[str, int] = {}
    concept_names: dict[str, str] = {}
    world_files = sorted(WORLD_DIR.glob("*.md"))

    if len(world_files) != 21:
        errors.append(f"Expected 21 world files, found {len(world_files)}")

    for path in world_files:
        text = path.read_text(encoding="utf-8")
        world_id = f"W{path.name[:2]}"
        world_counts[world_id] = 0
        for section in REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{path.name}: missing section beginning {section!r}")

        for line_number, line in enumerate(text.splitlines(), start=1):
            match = ROW_RE.match(line)
            if not match:
                continue
            concept_id, node_type, concept, goal, prerequisites = (
                item.strip() for item in match.groups()
            )
            world_counts[world_id] += 1
            if concept_id in nodes:
                previous = nodes[concept_id][0]
                errors.append(
                    f"Duplicate ID {concept_id}: {previous.name} and {path.name}:{line_number}"
                )
            nodes[concept_id] = (path, node_type, concept, goal, prerequisites)
            normalized_name = re.sub(r"[^a-z0-9]+", " ", concept.lower()).strip()
            if normalized_name in concept_names:
                errors.append(
                    f"Duplicate concept name {concept!r}: "
                    f"{concept_names[normalized_name]} and {concept_id}"
                )
            concept_names[normalized_name] = concept_id
            if len(goal) < 12:
                errors.append(f"{concept_id}: goal is too short")

    dependency_graph: dict[str, list[str]] = {}
    for concept_id, (path, _node_type, _concept, _goal, prerequisites) in nodes.items():
        dependency_graph[concept_id] = []
        for prerequisite in ID_RE.findall(prerequisites):
            if prerequisite not in nodes:
                errors.append(
                    f"{concept_id} in {path.name}: unknown prerequisite {prerequisite}"
                )
            else:
                dependency_graph[concept_id].append(prerequisite)

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(concept_id: str, trail: list[str]) -> None:
        if concept_id in visiting:
            start = trail.index(concept_id)
            errors.append("Prerequisite cycle: " + " -> ".join(trail[start:] + [concept_id]))
            return
        if concept_id in visited:
            return
        visiting.add(concept_id)
        trail.append(concept_id)
        for prerequisite in dependency_graph.get(concept_id, []):
            visit(prerequisite, trail)
        trail.pop()
        visiting.remove(concept_id)
        visited.add(concept_id)

    for concept_id in dependency_graph:
        visit(concept_id, [])

    markdown_files = list(ROOT.rglob("*.md")) + [ROOT.parent / "mindmap.md"]
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.split("#", 1)[0]
            if "://" in target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT.parent)}: broken link {raw_target}")

    registry = (ROOT / "coverage-registry.md").read_text(encoding="utf-8")
    registry_world_counts = {
        world_id: int(count)
        for world_id, count in re.findall(
            r"^\| (W\d{2}) \| [^|]+ \| (\d+) \|", registry, flags=re.MULTILINE
        )
    }
    for world_id, count in world_counts.items():
        declared = registry_world_counts.get(world_id)
        if declared is None:
            errors.append(f"coverage-registry.md: missing row for {world_id}")
        elif declared != count:
            errors.append(
                f"coverage-registry.md: {world_id} declares {declared} nodes, found {count}"
            )
    declared_match = re.search(
        r"\| \*\*Total\*\* \| \*\*21 domains\*\* \| \*\*(\d+)\*\*", registry
    )
    if not declared_match:
        errors.append("coverage-registry.md: total node declaration not found")
    elif int(declared_match.group(1)) != len(nodes):
        errors.append(
            f"Registry declares {declared_match.group(1)} nodes, but worlds contain {len(nodes)}"
        )

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    counts: dict[str, int] = {}
    for concept_id in nodes:
        prefix = concept_id.split("-", 1)[0]
        counts[prefix] = counts.get(prefix, 0) + 1

    print("VALIDATION PASSED")
    print(f"Worlds: {len(world_files)}")
    print(f"Unique concept nodes: {len(nodes)}")
    print(f"Concept families: {len(counts)}")
    print(f"Markdown files checked: {len(markdown_files)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
