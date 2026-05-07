import sys
import os

from detector import check_blur, check_brightness, check_noise, check_contrast
from detector import calc_score, find_issues, get_label
from utils import load_img, get_images_from_folder, print_result


def run(path):
    img = load_img(path)

    blur       = check_blur(img)
    noise      = check_noise(img)
    brightness = check_brightness(img)
    contrast   = check_contrast(img)

    score  = calc_score(blur, noise, brightness, contrast)
    issues = find_issues(blur, noise, brightness, contrast)
    label  = get_label(score)

    print_result(path, blur, noise, brightness, contrast, score, issues, label)

    return score


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python3 main.py <image or folder>")
        sys.exit(1)

    target = sys.argv[1]

    if os.path.isdir(target):
        paths = get_images_from_folder(target)
        if not paths:
            print("no images found")
            sys.exit(1)

        print(f"\nfound {len(paths)} image(s) in '{target}'\n")

        scores = []
        for p in paths:
            s = run(p)
            scores.append(s)

        avg = sum(scores) / len(scores)
        bad = sum(1 for s in scores if s < 50)
        print(f"\ntotal: {len(scores)} images | avg score: {avg:.1f} | bad: {bad}\n")

    else:
        run(target)
