import cv2
import numpy as np
import matplotlib.pyplot as plt

def display_image(title,image):
    plt.figure(figsize=(8,8))
    if len(image.shape)==2:
        plt.imshow(image,cmap="gray")
    else:
        plt.imshow(cv2.cvtColor(image,cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")
    plt.show()
def edge_detection(image_path):
    image=cv2.imread(image_path)
    if image is None:
        print("error")
        return
    gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image("original greyscale image",gray_image)
    print("select an option")
    print("1.sobel edge detection")
    print("2.canny edge detection")
    print("3.laplacian edge detection")
    print("4.gaussian smoothing")
    print("5.median filtering")
    print("6.exitr")
    while True:
        choice=input("enter your choice...(1,6):")
        if choice=="1":
            x=cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize=3)
            y=cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize=3)
            c=cv2.bitwise_or(x.astype(np.uint8),y.astype(np.uint8))
            display_image("sobel edge detection",c)
        elif choice=="3":
            l=cv2.Laplacian(gray_image,cv2.CV_64F)
            display_image("laplactian edge detection",np.abs(l).astype(np.uint8))
        elif choice=="6":
            print("exit")
            break
edge_detection("fdgs.jpg")