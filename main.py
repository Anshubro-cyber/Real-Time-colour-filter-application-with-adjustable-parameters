import cv2
import numpy as np

def apply_color_filter(image, filter_type, intensity):
    """Apply the specified color filter to the image with given intensity."""
    filtered_image = image.copy()

    if filter_type == "red_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], intensity)
    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0
        filtered_image[:, :, 0] = cv2.add(filtered_image[:, :, 0], intensity)
    elif filter_type == "green_tint":
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], intensity)
    elif filter_type == "increase_red":
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], intensity)
    elif filter_type == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], intensity)
    
    return filtered_image


# Load image
image_path = 'example.jpeg'
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
    exit()

filter_type = "original"
intensity = 50  # default intensity
save_count = 1

print("Press the following keys to apply filters:")
print("r - Red Tint")
print("b - Blue Tint")
print("g - Green Tint")
print("i - Increase Red")
print("d - Decrease Blue")
print("↑ / ↓ - Adjust intensity")
print("s - Save current image")
print("q - Quit")

while True:
    if filter_type != "original":
        filtered_image = apply_color_filter(image, filter_type, intensity)
    else:
        filtered_image = image.copy()

    # Display current settings on the image
    display_image = filtered_image.copy()
    text = f"Filter: {filter_type} | Intensity: {intensity}"
    cv2.putText(display_image, text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.imshow("Filtered Image", display_image)

    key = cv2.waitKey(0) & 0xFF

    if key == ord('r'):
        filter_type = "red_tint"
    elif key == ord('b'):
        filter_type = "blue_tint"
    elif key == ord('g'):
        filter_type = "green_tint"
    elif key == ord('i'):
        filter_type = "increase_red"
    elif key == ord('d'):
        filter_type = "decrease_blue"
    elif key == 82:  # Up arrow
        intensity = min(intensity + 10, 255)
    elif key == 84:  # Down arrow
        intensity = max(intensity - 10, 0)
    elif key == ord('s'):
        filename = f"filtered_{filter_type}_{save_count}.jpg"
        cv2.imwrite(filename, filtered_image)
        print(f"Saved {filename}")
        save_count += 1
    elif key == ord('q'):
        print("Exiting...")
        break
    else:
        print("Invalid key. Use 'r', 'b', 'g', 'i', 'd', arrows, 's', or 'q'.")

cv2.destroyAllWindows()
