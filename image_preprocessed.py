import os
import cv2
import numpy as np




def get_image_location():
    ACCEPTED_JP = r"F:\Aviation\Photos\Final\Accepted"

    image_array = []

    for file in os.listdir(ACCEPTED_JP):
        path = os.path.join(ACCEPTED_JP, file)
        image_array.append(path)

    print(f"Found {len(image_array)} Images In Accepted")

    return image_array

def image_loader(img_path):
    imported_image = cv2.imread(img_path)
    return imported_image

def show_image(img):
    cv2.imshow("Aircraft", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return


def preprocess_image(img):
    # convert to grayscale (removes color, keeps structure)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    return gray

def get_center_roi(img):
    h, w = img.shape[:2]
    y1 = int(h * .25)
    y2 = int(h * .75)
    x1 = 0
    x2 = w
    roi = img[y1:y2, x1:x2]
    return roi, (x1, y1)
    
def test_roi():
    images = get_image_location()

    img_path = images[18]  # pick first image

    img = image_loader(img_path)
    gray = preprocess_image(img)

    roi, offset = get_center_roi(gray)

    print("Testing:", img_path)

    cv2.imshow("Original Gray", gray)
    cv2.imshow("Center ROI", roi)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

def main():
    test_roi()
    #images = get_image_location()

    #processed_images = []
    #for img_path in images:
     #   img = image_loader(img_path)
      #  processed = preprocess_image(img)
       # processed_images.append((img_path, processed))
    #print("Preprocessing Complete. Processed", len(processed_images))


if __name__ == "__main__":
    main()
