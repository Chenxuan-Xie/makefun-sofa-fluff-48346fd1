"""Write the entry picture to /output/entry.png.

The picture (entry.png beside this file) is an original editorial
cartoon made for this bounty: a golden retriever sitting proudly amid
the exploded fluff of a torn teal sofa cushion, stuffing on its head
and nose, paw prints trailing through the wreckage, captioned
"I HAVE NEVER SEEN THAT CUSHION." It was generated from that brief,
then converted to a 1024x1024 palette PNG (256 colours, Floyd-Steinberg
dithering) so the file stays well under the 1 MiB gate.
"""
import os
import shutil
import struct


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        header = f.read(24)
    # PNG signature, then IHDR width/height: the gate wants 1024x1024.
    assert header[:8] == b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II", header[16:24]) == (1024, 1024)
    assert os.path.getsize(src) <= 1048576
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
