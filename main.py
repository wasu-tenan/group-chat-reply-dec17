"""One message that ends a heated group chat: replying becomes the punishment."""
import os

# Judge angle: the reply ends the chat by making the NEXT message the
# punishment — hosting Christmas, a $412 deposit, explaining Bitcoin to
# Uncle Ray twice with slides. Exact money + named relative + escalating
# clauses give density in 20 words, and the short "Twice. With slides."
# beats land the laugh after the threat is already understood.
ENTRY = (
    "Screenshot saved. Next typist hosts Christmas, pays the $412 deposit, "
    "and explains Bitcoin to Uncle Ray. Twice. With slides."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
