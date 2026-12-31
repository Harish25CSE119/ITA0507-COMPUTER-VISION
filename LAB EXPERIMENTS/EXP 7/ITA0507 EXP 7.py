import cv2

# Read the video
cap = cv2.VideoCapture("video.mp4")

if not cap.isOpened():
    print("Video not found")
else:
    fps = cap.get(cv2.CAP_PROP_FPS)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        # Display normal video
        cv2.imshow("Normal Video", frame)
        if cv2.waitKey(int(1000/fps)) & 0xFF == ord('q'):
            break

        # Display slow motion
        cv2.imshow("Slow Motion", frame)
        if cv2.waitKey(int(2000/fps)) & 0xFF == ord('q'):
            break

        # Display fast motion
        cv2.imshow("Fast Motion", frame)
        if cv2.waitKey(int(250/fps)) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
