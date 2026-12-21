import cv2


def cartoonize(image_color):
    """Apply a stylization filter to produce a cartoon-like frame."""
    return cv2.stylization(image_color, sigma_s=100, sigma_r=0.3)


def detect_edges_canny(image_color, threshold_1=30, threshold_2=80):
    """Convert frame to grayscale and apply Canny edge detection."""
    image_gray = cv2.cvtColor(image_color, cv2.COLOR_BGR2GRAY)
    return cv2.Canny(image_gray, threshold_1, threshold_2)


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Could not open webcam.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            cv2.imshow("Live Edge Detection", detect_edges_canny(frame))
            cv2.imshow("Webcam Video", frame)
            if cv2.waitKey(1) == 13:  # Enter key
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
