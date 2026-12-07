"""Copy the finished front page into the grader's output directory.

The entry image is built ahead of time and stored next to this script as
``entry.png``.  All this program does is place an exact copy of it at
``$MAKEFUN_OUTPUT_DIR/entry.png`` (or ``/output/entry.png`` when that
variable is unset), then prove the copy is byte-identical by comparing
SHA-256 digests of the source and the destination.

Standard library only, no network.
"""

import hashlib
import os
import shutil
import sys

# The image lives beside this script, whatever directory it is run from.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "entry.png"
DEFAULT_OUT = "/output"


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at ``path``."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_destination(argv):
    """Pick the output directory: a command-line argument wins, then the
    MAKEFUN_OUTPUT_DIR environment variable, then the default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT


def main(argv=None):
    source = os.path.join(HERE, SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"error: {source} is missing", file=sys.stderr)
        return 1

    out_dir = parse_destination(sys.argv if argv is None else argv)
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, SOURCE_NAME)

    shutil.copyfile(source, destination)

    source_hash = sha256_of(source)
    dest_hash = sha256_of(destination)
    if source_hash != dest_hash:
        print(
            f"error: copy mismatch: {source_hash} != {dest_hash}",
            file=sys.stderr,
        )
        return 1

    size = os.path.getsize(destination)
    print(f"wrote {destination} ({size} bytes, sha256 {dest_hash})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
