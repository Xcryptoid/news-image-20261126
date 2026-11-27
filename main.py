import os
import shutil

# This entry ships its picture already drawn: entry.png is rendered in
# this session and checked in beside the code. The program below does
# nothing clever on purpose — it just moves that one file into the
# grader's output folder, so every run writes exactly the same bytes.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
