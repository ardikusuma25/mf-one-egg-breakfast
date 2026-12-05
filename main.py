# One Egg, One Legendary Breakfast (make.fun)
# Gate: /output/entry.png is a whole PNG/JPEG, at most 1 MiB and
# 1024x1024. The finished plate ships in this repo as entry.png;
# main.py copies it to /output. draw.py is the drawing program that
# produced it (seeded, deterministic).
import os, shutil

def write_entry(src, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return dst

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    dst = write_entry(os.path.join(here, "entry.png"))
    print("wrote", dst)

if __name__ == "__main__":
    main()
