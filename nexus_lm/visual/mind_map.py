import re
from typing import List
from pydantic import BaseModel

class MindMapNode(BaseModel):
    """
    Visual map node structured for UI logic.
    """
    label: str
    children: List['MindMapNode'] = []

    # We allow recursive tree building
    model_config = {"arbitrary_types_allowed": True}

class MindMapEngine:
    """
    Visual Intelligence engine that extracts nodes directly from <thought> tags.
    """
    def __init__(self, max_label_length: int = 50):
        self.max_label_length = max_label_length
        self.thought_pattern = re.compile(r"<thought>(.*?)</thought>", re.DOTALL)
        self.split_pattern = re.compile(r"[\n\.]+")

    def extract_from_trajectory(self, trajectory: str) -> MindMapNode:
        """
        Parses reasoning trajectories into concise mind map nodes.
        Automatically truncates long reasoning lines to max_label_length.
        """
        matches = list(self.thought_pattern.finditer(trajectory))
        root = MindMapNode(label="Root Problem")

        if not matches:
            return root

        # Simplistic parsing of reasoning steps separated by newline or period.
        thoughts = matches[-1].group(1).strip()
        parts = self.split_pattern.split(thoughts)

        for part in parts:
            part = part.strip()
            if not part:
                continue

            # Truncate visual node label
            if len(part) > self.max_label_length:
                part = part[:self.max_label_length-3] + "..."

            root.children.append(MindMapNode(label=part))

        return root

    def summarize_nodes(self, root: MindMapNode) -> str:
        """
        Summarizes the mind map nodes into a highly in-depth skeleton for written works, novels, or books.
        """
        skeleton = []
        skeleton.append(f"# Comprehensive Skeleton Outline: {root.label}")
        skeleton.append("This document serves as a foundational structure generated from the mind map. Expand upon each section to form the complete narrative.")

        # Keep track of visited nodes to prevent cycles in graphs
        visited = set()

        def _traverse(node: MindMapNode, depth: int):
            # Limit depth for formatting sake and cycle breaking just in case
            if depth > 6:
                return

            node_id = id(node)
            if node_id in visited:
                return
            visited.add(node_id)

            prefix = "#" * (depth + 1)
            for i, child in enumerate(node.children):
                child_id = id(child)
                if child_id not in visited:
                    skeleton.append(f"{prefix} {child.label}")
                    skeleton.append(f"-> Expansion point: Detail the implications, related entities, and specific arguments for '{child.label}'.")
                    if child.children:
                        _traverse(child, depth + 1)

        _traverse(root, 1)

        return "\n\n".join(skeleton)
