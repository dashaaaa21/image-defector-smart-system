import os
import cv2


EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"}


def load_img(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"no such file: {path}")

    ext = os.path.splitext(path)[1].lower()
    if ext not in EXTENSIONS:
        raise ValueError(f"unsupported format: {ext}")

    img = cv2.imread(path)
    if img is None:
        raise ValueError(f"opencv couldn't read: {path}")

    return img


def get_images_from_folder(folder):
    if not os.path.isdir(folder):
        raise NotADirectoryError(f"not a folder: {folder}")

    result = []
    for f in sorted(os.listdir(folder)):
        if os.path.splitext(f)[1].lower() in EXTENSIONS:
            result.append(os.path.join(folder, f))

    return result


def print_result(path, blur, noise, brightness, contrast, score, issues, label):
    print("-" * 45)
    print(f"file:       {os.path.basename(path)}")
    print(f"blur:       {blur:.1f}")
    print(f"noise:      {noise:.1f}")
    print(f"brightness: {brightness:.1f}")
    print(f"contrast:   {contrast:.1f}")
    print(f"score:      {score}/100  -> {label}")
    if issues:
        print(f"problems:   {', '.join(issues)}")
    print("-" * 45)
