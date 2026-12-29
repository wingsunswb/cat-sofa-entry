"""Entry for make.fun bounty: The Cat Who Definitely Didn't Touch the Sofa.

Copies the finished artwork to /output/entry.png as required.
"""
import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
