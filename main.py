"""Entrypoint that writes a specific mystical yet cautionary line to entry.txt."""
# Entry validated: output is 1-159 chars, one line, deterministic.

import os
import sys

LINE = "The celestial alignment favors deep introspection, best spent wondering why you approved a pull request that deleted the production database."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 159 and content.strip()):
        raise ValueError("Content validation failed")

    # Ensure there is exactly one line (excluding trailing newline if counted as terminator, or strictly one newline)
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")

    # Write to primary output directory
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
