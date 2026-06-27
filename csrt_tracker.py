import cv2

cap = cv2.VideoCapture(0)

ret, frame = cap.read()

if ret == False:
    print("Camera not opened")
    exit()

bbox = cv2.selectROI("Select Object", frame, False)
cv2.destroyAllWindows()

tracker = cv2.legacy.TrackerCSRT_create()
tracker.init(frame, bbox)

while True:
    ret, frame = cap.read()

    if ret == False:
        break

    ok, bbox = tracker.update(frame)

    if ok:
        x = int(bbox[0])
        y = int(bbox[1])
        w = int(bbox[2])
        h = int(bbox[3])

        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Tracking...", (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Lost Target!", (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Object Tracking", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()