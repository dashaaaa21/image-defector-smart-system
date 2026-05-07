import cv2
import numpy as np


# чим менше значення - тим більш розмите зображення
def check_blur(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.Laplacian(gray, cv2.CV_64F).var()


# середня яскравість пікселів від 0 до 255
def check_brightness(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gray.mean()


# шум = наскільки пікселі "скачуть" відносно середнього
def check_noise(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return np.std(gray)


# різниця між найсвітлішим і найтемнішим пікселем
def check_contrast(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return float(gray.max() - gray.min())


# рахуємо фінальний бал від 0 до 100
def calc_score(blur, noise, brightness, contrast):
    score = 100

    if blur < 100:
        score -= 30
    if noise > 50:
        score -= 20
    if brightness < 50 or brightness > 200:
        score -= 20
    if contrast < 50:
        score -= 20

    return max(score, 0)


# збираємо список конкретних проблем зображення
def find_issues(blur, noise, brightness, contrast):
    problems = []

    if blur < 100:
        problems.append("blurry")
    if noise > 50:
        problems.append("too noisy")
    if brightness < 50:
        problems.append("too dark")
    elif brightness > 200:
        problems.append("overexposed")
    if contrast < 50:
        problems.append("low contrast")

    return problems


# загальна оцінка якості одним словом
def get_label(score):
    if score >= 80:
        return "GOOD"
    elif score >= 50:
        return "OK"
    return "BAD"
