import cv2

for i in range(10):

    print(f"Testing camera {i}")

    cap = cv2.VideoCapture(i)

    if cap.isOpened():

        ret, frame = cap.read()

        if ret:
            print(f"Camera {i} WORKS")
        else:
            print(f"Camera {i} opens but no frame")

    else:
        print(f"Camera {i} FAILED")

    cap.release()
