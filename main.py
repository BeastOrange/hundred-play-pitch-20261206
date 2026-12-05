from pathlib import Path

ENTRY = "\n".join(
    [
        "Name: Fossil Racket",
        "Hook: Weld mismatched bones into fake dinosaurs to swindle rich museum donors, then outsmart the copycats and mutated fossils your own past hoaxes create.",
        "Core loop: Pry open three crates, pin heavy skulls, ribs, and flippers onto a wobbling wire rig before the curtain rises, daub plaster over your seams, and chisel a bogus trait plaque.",
        "Why replay: Procedural bone weights and donor crazes shift each night; every sold hoax enters a shareable field guide that compounds across runs: later digs unearth hybrid bones from your old fakes, rivals peddle knockoffs of your winning silhouettes, and inspectors X-ray your overused joints.",
    ]
)


def main() -> None:
    """Write ENTRY to the first writable output path and print it."""
    for candidate in ("/output/entry.txt", "/tmp/entry.txt", "./output/entry.txt"):
        path = Path(candidate)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(ENTRY)


if __name__ == "__main__":
    main()
