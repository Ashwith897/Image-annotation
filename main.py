# Import necessary libraries
import cv2
import matplotlib.pyplot as plt

# Load image
image_path = 'example.jpg'

# Read image (BGR). Check file exists before further processing.
im_bgr = cv2.imread(image_path)
if im_bgr is None:
	raise FileNotFoundError(f"Image not found: {image_path}")

# We'll draw using BGR (OpenCV expects BGR color ordering), then convert to RGB for display.
image_bgr = im_bgr.copy()
(h, w, _) = image_bgr.shape

# Rectangle 1 form top left corner
rect1_width, rect1_height = 150, 150
top_left1 = (20, 20)
bottom_right1 = (top_left1[0] + rect1_width, top_left1[1] + rect1_height)

cv2.rectangle(image_bgr, top_left1, bottom_right1, (0, 255, 255), 3)

# Rectangle 2 form bottom right corner
rect2_width, rect2_height = 100, 100
top_left2 = (w - rect2_width - 20, h - rect2_height - 20)
bottom_right2 = (top_left2[0] + rect2_width, top_left2[1] + rect2_height)

# correct parameter order: top-left then bottom-right
cv2.rectangle(image_bgr, top_left2, bottom_right2, (0, 153, 0), 3)

# Calculate centers of circle
center1_x = top_left1[0] + rect1_width // 2
center1_y = top_left1[1] + rect1_height // 2
center2_x = top_left2[0] + rect2_width // 2
center2_y = top_left2[1] + rect2_height // 2

# Colors for circles: (0, 255, 0) is green and (102, 102, 255) is light blue
cv2.circle(image_bgr, (center1_x, center1_y),  15, (0, 255, 0), -1)
cv2.circle(image_bgr, (center2_x, center2_y),  15, (102, 102, 255), -1)

# Draw line between centers and add text annotations
cv2.line(image_bgr, (center1_x, center1_y), (center2_x, center2_y), (0, 255, 0), 3)
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(image_bgr, 'region 1', (top_left1[0], top_left1[1] - 10), font, 0.7, (0, 255, 255),2, cv2.LINE_AA)
cv2.putText(image_bgr, 'region 2', (top_left2[0], top_left2[1] - 10), font, 0.7, (255, 0, 0),2, cv2.LINE_AA)
cv2.putText(image_bgr, 'Center 1', (center1_x - 40, center1_y + 40), font, 0.6, (0,255,0),2, cv2.LINE_AA)
cv2.putText(image_bgr, 'Center 2', (center2_x - 40, center2_y + 40), font, 0.6, (102,102,255),2, cv2.LINE_AA)

# Draw arrow from top to bottom on the right side
arrow_start = (w - 50, 20)
arrow_end = (w - 50, h - 20)
cv2.arrowedLine(image_bgr, arrow_start, arrow_end, (255, 255, 0), 3, tipLength = 0.05)
cv2.arrowedLine(image_bgr, arrow_end, arrow_start, (255, 0, 255), 3, tipLength = 0.05)

# annotate the height value
height_label_position = (arrow_start[0] - 150, (arrow_start[1] + arrow_end[1]) // 2)
cv2.putText(image_bgr, f'Height: {h}px', height_label_position, font, 0.8, (255, 255, 0), 2, cv2.LINE_AA)

# Convert to RGB for Matplotlib display
image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

# display the changed image
plt.figure(figsize=(12, 8))
plt.imshow(image_rgb)
plt.title('Annotated Image')
plt.axis('off')
plt.show()