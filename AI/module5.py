"""what is cv  ? 
Computer Vision is a field of Artificial Intelligence that helps 
computers understand and analyze images and videos.

Example:
- Face unlock on mobile phones.
- Self-driving cars detecting roads and people.
- CCTV cameras detecting suspicious activities.
- Medical systems identifying diseases from X-ray images.
- Google Lens recognizing objects.


---------->How does Computer Vision work?
1. Capture an image using a camera.
2. Read the image using a computer.
3. Process the image.
4. Apply an AI or ML model.
5. Identify objects or patterns.
6. Display the result.

""" 

# -------------------------------------------------
# install =  pip install opencv-python matplotlib

# ------------------display image using python ---------------------------------

import cv2
import matplotlib.pyplot as plt

# Read image
# img = cv2.imread("image.png")
#
# # Convert BGR to RGB
# img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#
# # Display image
# plt.imshow(img)
# plt.title("My First Image")
# plt.axis("off")
# plt.show()


# -------------------convert image into grayscale------------------------
# import cv2
# import matplotlib.pyplot as plt
#
# img = cv2.imread("image.png")
#
# # Convert to grayscale
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#
# plt.imshow(gray, cmap="gray")
# plt.title("Grayscale Image")
# plt.axis("off")
# plt.show()

# -------------image resizing------------------

# import cv2
# import matplotlib.pyplot as plt

# img = cv2.imread("photo.jpg")

# # Resize image
# resized = cv2.resize(img, (300, 300))

# resized = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

# plt.imshow(resized)
# plt.title("Resized Image")
# plt.axis("off")
# plt.show()

# ----------------face detection-------------------

import cv2

print(cv2.__version__)
print(cv2.__file__)
print(hasattr(cv2, 'CascadeClassifier'))
# Load image
img = cv2.imread("image.png")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Detect faces
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5
)

# Draw rectangles
for (x, y, w, h) in faces:
    cv2.rectangle(
        img,
        (x, y),
        (x+w, y+h),
        (0, 255, 0),
        2
    )

print("Total faces detected:", len(faces))

cv2.imshow("Face Detection", img)

cv2.waitKey(0)
cv2.destroyAllWindows()


# ------------------face detection with real vidio----------------

# import cv2
#
# # Load Haar Cascade face detection model
# face_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
# )
#
# # Open webcam
# cap = cv2.VideoCapture(0)
#
# if not cap.isOpened():
#     print("Error: Cannot open webcam")
#     exit()
#
# while True:
#
#     # Capture frame from webcam
#     ret, frame = cap.read()
#
#     if not ret:
#         print("Error: Cannot read frame")
#         break
#
#     # Convert color image into grayscale
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#
#     # Detect faces
#     faces = face_cascade.detectMultiScale(
#         gray,
#         scaleFactor=1.1,
#         minNeighbors=5,
#         minSize=(30, 30)
#     )
#
#     # Draw rectangle around detected faces
#     for (x, y, w, h) in faces:
#
#         cv2.rectangle(
#             frame,
#             (x, y),
#             (x + w, y + h),
#             (0, 255, 0),
#             2
#         )
#
#         # Display face detected text
#         cv2.putText(
#             frame,
#             "Face Detected",
#             (x, y - 10),
#             cv2.FONT_HERSHEY_SIMPLEX,
#             0.7,
#             (0, 255, 0),
#             2
#         )
#
#     # Display total face count
#     cv2.putText(
#         frame,
#         f"Total Faces: {len(faces)}",
#         (20, 40),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         1,
#         (0, 0, 255),
#         2
#     )
#
#     # Show webcam video
#     cv2.imshow("Face Detection System", frame)
#
#     # Press Q to exit
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# # Release webcam
# cap.release()
# cv2.destroyAllWindows()