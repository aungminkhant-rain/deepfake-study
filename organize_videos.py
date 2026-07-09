"""
Copy FaceForensics++ videos into the Streamlit app's expected folder structure.

Selection strategy: maximum identity variety.
Each of the 10 available FF++ YouTube identities is used exactly once as the
"visible face" — 5 faces in pre-test, 5 different faces in post-test.

Usage:
  1. Unzip ff_data.zip so ./ff_data/ sits next to this script.
  2. Run: python organize_videos.py
  3. Videos are copied into videos/pre/ and videos/post/ with correct names.

The NN_ display prefixes in post-test are shuffled with a different seed
so the order of manipulation types differs from pre-test.
"""

import shutil
import random
from pathlib import Path

FF = Path("ff_data")
OUT_PRE = Path("videos/pre")
OUT_POST = Path("videos/post")

# --- Pre-test: visible faces are 866, 253, 481, 585, 672 ---
PRE_SOURCES = {
    "original":       FF / "original_sequences/youtube/c23/videos/866.mp4",             # face 866
    "deepfakes":      FF / "manipulated_sequences/Deepfakes/c23/videos/183_253.mp4",    # face 253 (source)
    "faceswap":       FF / "manipulated_sequences/FaceSwap/c23/videos/469_481.mp4",     # face 481 (source)
    "face2face":      FF / "manipulated_sequences/Face2Face/c23/videos/585_599.mp4",    # face 585 (target)
    "neuraltextures": FF / "manipulated_sequences/NeuralTextures/c23/videos/672_720.mp4",  # face 672 (target)
}

# --- Post-test: visible faces are 878, 183, 469, 599, 720 (no overlap with pre) ---
POST_SOURCES = {
    "original":       FF / "original_sequences/youtube/c23/videos/878.mp4",             # face 878
    "deepfakes":      FF / "manipulated_sequences/Deepfakes/c23/videos/253_183.mp4",    # face 183 (source)
    "faceswap":       FF / "manipulated_sequences/FaceSwap/c23/videos/481_469.mp4",     # face 469 (source)
    "face2face":      FF / "manipulated_sequences/Face2Face/c23/videos/599_585.mp4",    # face 599 (target)
    "neuraltextures": FF / "manipulated_sequences/NeuralTextures/c23/videos/720_672.mp4",  # face 720 (target)
}


def copy_and_shuffle(sources: dict, out_dir: Path, seed: int):
    out_dir.mkdir(parents=True, exist_ok=True)
    for f in out_dir.glob("*.mp4"):
        f.unlink()

    labels = list(sources.keys())
    rng = random.Random(seed)
    rng.shuffle(labels)

    missing = []
    for i, label in enumerate(labels, start=1):
        src = sources[label]
        dst = out_dir / f"{i:02d}_{label}.mp4"
        if not src.exists():
            missing.append(src)
            print(f"  [MISSING] {src}")
            continue
        shutil.copy(src, dst)
        print(f"  {src.name}  ->  {dst.name}")
    return missing


if __name__ == "__main__":
    if not FF.exists():
        print(f"ERROR: {FF} folder not found. Unzip ff_data.zip next to this script first.")
        raise SystemExit(1)

    print("Pre-test videos:")
    missing_pre = copy_and_shuffle(PRE_SOURCES, OUT_PRE, seed=42)
    print("\nPost-test videos:")
    missing_post = copy_and_shuffle(POST_SOURCES, OUT_POST, seed=17)

    if missing_pre or missing_post:
        print("\nSome files were missing. Check your ff_data folder.")
    else:
        print("\nAll 10 videos organized. You can now run:  streamlit run app.py")
