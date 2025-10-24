import sys
from PIL import Image
import pytesseract
import re
import cv2
import numpy as np
from rapidfuzz import fuzz
import pdf2image

def pdftoimg(pdfpath):
    return pdf2image.convert_from_path(pdfpath)[0]


def showImg(cv_img):
    pil_img = Image.fromarray(cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB))
    pil_img.show()


def pil_to_cv(pil_image):
    """
    Convert a PIL.Image.Image to an OpenCV (NumPy) image.
    Handles color mode automatically (RGB → BGR).
    """
    cv_image = np.array(pil_image)
    if pil_image.mode == "RGB":
        cv_image = cv2.cvtColor(cv_image, cv2.COLOR_RGB2BGR)
    elif pil_image.mode == "RGBA":
        cv_image = cv2.cvtColor(cv_image, cv2.COLOR_RGBA2BGR)
    elif pil_image.mode == "L":  
        pass   
    return cv_image


def cv_to_pil(cv_image):
    """
    Convert an OpenCV (NumPy) image to a PIL.Image.Image.
    Handles BGR → RGB color correction automatically.
    """
    if len(cv_image.shape) == 3 and cv_image.shape[2] == 3:
        cv_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
    return Image.fromarray(cv_image)


def processingImg(PILIMAGE):
    cv_img = cv2.cvtColor(np.array(PILIMAGE), cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
    resizeing = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    finalImg = resizeing
    return finalImg


img = pdftoimg("fuck_you.pdf")
proimg = processingImg(img)
showImg(proimg)
