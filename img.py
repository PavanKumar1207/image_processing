import cv2

import numpy as np

img = cv2.imread("input.png")

clone = img.copy()

cx, cy = -1, -1

radius = 60  # adjust if needed

def mouse(event, x, y, flags, param):

global cx, cy

if event == cv2.EVENT_LBUTTONDOWN:

    cx, cy = x, y

    print(f"Center selected at: {cx}, {cy}")

cv2.namedWindow("Select Circle Center")

cv2.setMouseCallback("Select Circle Center", mouse)

while True:

temp = clone.copy()

if cx != -1:

    cv2.circle(temp, (cx, cy), radius, (0, 255, 0), 2)

cv2.imshow("Select Circle Center", temp)



if cv2.waitKey(1) & 0xFF == 27:  # ESC

    break

cv2.destroyAllWindows()

---- Mask & Paste ----

mask = np.zeros(img.shape[:2], dtype=np.uint8)

cv2.circle(mask, (cx, cy), radius, 255, -1)

circle = cv2.bitwise_and(img, img, mask=mask)

x1, y1 = cx-radius, cy-radius

x2, y2 = cx+radius, cy+radius

circle_crop = circle[y1:y2, x1:x2]

circle_mask = mask[y1:y2, x1:x2]

new_x, new_y = 50, 50

roi = img[new_y:new_y+2radius, new_x:new_x+2radius]

roi_bg = cv2.bitwise_and(roi, roi, mask=cv2.bitwise_not(circle_mask))

circle_fg = cv2.bitwise_and(circle_crop, circle_crop, mask=circle_mask)

img[new_y:new_y+2radius, new_x:new_x+2radius] = roi_bg + circle_fg

cv2.imwrite("output.png", img)

print("Done ✔")
