#import cv2
#import numpy as np
#import os
#from datetime import datetime
#
## Define different filter kernels
#
## 1. Sharpening filter
#def get_sharpening_kernel():
#    return np.array([[1, 0, 1],
#                     [-5, 3, 0],
#                     [0, 0, 0]])
#
## 2. Gaussian Blur
#def get_gaussian_blur_kernel():
#    return np.array([[1, 2, 1],
#                     [2, 4, 2],
#                     [1, 2, 1]]) / 16
#
## 3. Edge Detection (Sobel)
#def get_sobel_edge_detection_kernel():
#    return np.array([[-1, -2, -1],
#                     [0, 0, 0],
#                     [1, 2, 1]])
#
## 4. Emboss Effect
#def get_emboss_kernel():
#    return np.array([[-2, -1, 0],
#                     [-1,  1, 1],
#                     [ 0,  1, 2]])
#
## 5. Motion Blur
#def get_motion_blur_kernel():
#    return np.array([[1, 1, 1],
#                     [1, 1, 1],
#                     [1, 1, 1]]) / 3
#
## 6. Box Blur
#def get_box_blur_kernel():
#    return np.array([[1, 1, 1],
#                     [1, 1, 1],
#                     [1, 1, 1]]) / 9
#
## 7. Sepia Tone
#def apply_sepia(frame):
#    kernel = np.array([[0.393, 0.769, 0.189],
#                       [0.349, 0.686, 0.168],
#                       [0.272, 0.534, 0.131]])
#    sepia_frame = cv2.transform(frame, kernel)
#    return np.clip(sepia_frame, 0, 255)  # Use np.clip instead of cv2.clip
#
## 8. Invert Colors
#def invert_colors(frame):
#    return cv2.bitwise_not(frame)
#
## 9. Pixelation
#def pixelate(frame, pixel_size=10):
#    height, width = frame.shape[:2]
#    frame_resized = cv2.resize(frame, (width // pixel_size, height // pixel_size))
#    return cv2.resize(frame_resized, (width, height), interpolation=cv2.INTER_NEAREST)
#
## 10. Cartoon Effect
#def cartoon_effect(frame):
#    # Convert to grayscale
#    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#    # Apply a median blur
#    gray = cv2.medianBlur(gray, 5)
#    # Detect edges using adaptive threshold
#    edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
#                                  cv2.THRESH_BINARY, 9, 9)
#    # Apply bilateral filter to smooth the image
#    color = cv2.bilateralFilter(frame, 9, 300, 300)
#    # Combine the edges with the color image
#    cartoon = cv2.bitwise_and(color, color, mask=edges)
#    return cartoon
#
## Initial filter (sharpening)
#current_filter = get_sharpening_kernel()
#
#flip_mode = 1
#
## Open the camera
#cap = cv2.VideoCapture(0)
#if not cap.isOpened():
#    print("Error: Unable to access the camera.")
#    exit()
#
## Path to save captured images
#save_path = '/Users/tanekanz/Codespace/python/captured_images'  # Specify the folder where images will be saved
#if not os.path.exists(save_path):
#    os.makedirs(save_path)
#
#while True:
#    # Capture a frame from the camera
#    ret, frame = cap.read()
#    if not ret:
#        print("Error: Unable to capture video.")
#        break
#        
#    if flip_mode is not None:
#        frame = cv2.flip(frame, flip_mode)
#
#    # Apply selected filter
#    if isinstance(current_filter, np.ndarray):  # If it's a kernel
#        # Convert to grayscale
#        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#        filtered_frame = cv2.filter2D(gray_frame, -1, current_filter)
#    else:  # If it's a function
#        filtered_frame = current_filter(frame)
#
#    # Display the filtered frame
#    cv2.imshow("Filtered Camera Feed", filtered_frame)
#
#    # Key press for changing filters or capturing an image:
#    key = cv2.waitKey(1) & 0xFF
#    if key == ord('1'):
#        current_filter = get_sharpening_kernel()
#        print("Sharpening filter applied.")
#    elif key == ord('2'):
#        current_filter = get_gaussian_blur_kernel()
#        print("Gaussian blur filter applied.")
#    elif key == ord('3'):
#        current_filter = get_sobel_edge_detection_kernel()
#        print("Edge detection filter applied.")
#    elif key == ord('4'):
#        current_filter = get_emboss_kernel()
#        print("Emboss effect applied.")
#    elif key == ord('5'):
#        current_filter = get_motion_blur_kernel()
#        print("Motion blur filter applied.")
#    elif key == ord('6'):
#        current_filter = get_box_blur_kernel()
#        print("Box blur filter applied.")
#    elif key == ord('7'):
#        current_filter = apply_sepia
#        print("Sepia tone filter applied.")
#    elif key == ord('8'):
#        current_filter = invert_colors
#        print("Invert colors filter applied.")
#    elif key == ord('9'):
#        current_filter = pixelate
#        print("Pixelation filter applied.")
#    elif key == ord('0'):
#        current_filter = cartoon_effect
#        print("Cartoon effect applied.")
#    elif key == ord(' '):  # Spacebar to capture image
#        # Generate a filename based on the current time
#        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
#        filename = os.path.join(save_path, f"captured_{timestamp}.jpg")
#        
#        # Save the captured image to the specified path
#        cv2.imwrite(filename, filtered_frame)
#        print(f"Image captured and saved as {filename}")
#    elif key == ord('q'):
#        break  # Exit the loop on 'q' key press
#
## Release the camera and close all OpenCV windows
#cap.release()
#cv2.destroyAllWindows()

import cv2
import numpy as np
import os
from datetime import datetime

# Define different filter kernels

# 1. Sepia Tone
def apply_sepia(frame):
    kernel = np.array([[0.393, 0.769, 0.189],
                       [0.349, 0.686, 0.168],
                       [0.272, 0.534, 0.131]])
    sepia_frame = cv2.transform(frame, kernel)
    return np.clip(sepia_frame, 0, 255)

# 2. Pink Tone
def apply_2(frame):
    kernel = np.array([[1.2, 0.12, 1],
                       [0.2, 1.2, 0.2],
                       [1, 0.12, 1.2]])
    sepia_frame = cv2.transform(frame, kernel)
    return np.clip(sepia_frame, 0, 255)
    
# 3. My Bloody Valentine Tone
def apply_3(frame):
    kernel = np.array([[1.3, 1.4, 0.4],
                       [0.44, 0.144, 0.333],
                       [3, 3.4, 4.4]])
    sepia_frame = cv2.transform(frame, kernel)
    return np.clip(sepia_frame, 0, 255)
    
# 4. Night Vision Tone
def apply_4(frame):
    kernel = np.array([[0.121, 0.122, 0.597],
                       [0.599, 0.888, 0.999],
                       [0.142, 0.43, 0.121]])
    sepia_frame = cv2.transform(frame, kernel)
    return np.clip(sepia_frame, 0, 255)
    
# 5. Manual
def apply_5(frame):
    state = 0
    print(state)
    if state == 0 :
        value = input("a = ")
        try:
            a = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
        value = input("b = ")
        try:
            b = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
        
        value = input("c = ")
        try:
            c = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
        
        value = input("d = ")
        try:
            d = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
        value = input("e = ")
        try:
            e = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
        value = input("f = ")
        try:
            f = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
        value = input("g = ")
        try:
            g = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
        value = input("h = ")
        try:
            h = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
        value = input("i = ")
        try:
            i = float(value)
        except ValueError:
            print("Invalid input. Please enter a valid float.")
            
    kernel = np.array([[a, b, c],
                       [d, e, f],
                       [g, h, i]])
    sepia_frame = cv2.transform(frame, kernel)
    state = 1
    print(state)
    return np.clip(sepia_frame, 0, 255)
    
    
## 2. Invert Colors
#def invert_colors(frame):
#    return cv2.bitwise_not(frame)
#
## 3. Pixelation
#def pixelate(frame, pixel_size=10):
#    height, width = frame.shape[:2]
#    frame_resized = cv2.resize(frame, (width // pixel_size, height // pixel_size))
#    return cv2.resize(frame_resized, (width, height), interpolation=cv2.INTER_NEAREST)
#
## 4. Cartoon Effect
#def cartoon_effect(frame):
#    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#    gray = cv2.medianBlur(gray, 5)
#    edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
#    color = cv2.bilateralFilter(frame, 9, 300, 300)
#    cartoon = cv2.bitwise_and(color, color, mask=edges)
#    return cartoon
#
## 5. Night Vision
#def night_vision(frame):
#    green_tint = frame.copy()
#    green_tint[:, :, 0] = 0
#    green_tint[:, :, 2] = 0
#    return cv2.convertScaleAbs(green_tint, alpha=1.5, beta=50)
#
## 6. Warm Tone
#def warm_tone(frame):
#    kernel = np.array([[1.2, 0.2, 0],
#                       [0.2, 1.2, 0],
#                       [0, 0.2, 1.2]])
#    warm_frame = cv2.transform(frame, kernel)
#    return np.clip(warm_frame, 0, 255)
#
## 7. Cool Tone
#def cool_tone(frame):
#    kernel = np.array([[0.8, 0.2, 0],
#                       [0.2, 0.8, 0],
#                       [0, 0.2, 1.2]])
#    cool_frame = cv2.transform(frame, kernel)
#    return np.clip(cool_frame, 0, 255)
#
## 8. Vintage Effect
#def vintage_effect(frame):
#    frame = apply_sepia(frame)
#    frame = cv2.convertScaleAbs(frame, alpha=0.7, beta=10)
#    return frame
#
## 9. Black and White (Grayscale)
#def black_and_white(frame):
#    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#
## 10. Negative Film
#def negative_film(frame):
#    return cv2.bitwise_not(frame)
#
## 11. Sketch Effect
#def sketch_effect(frame):
#    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#    invert_gray = cv2.bitwise_not(gray)
#    sketch = cv2.divide(gray, 255 - invert_gray, scale=256)
#    return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)
#
## 12. Oil Painting Effect
#def oil_painting_effect(frame):
#    return cv2.xphoto.oilPainting(frame, 7, 1)
#
## 13. Vignette Effect
#def vignette_effect(frame):
#    rows, cols = frame.shape[:2]
#    kernel_x = cv2.getGaussianKernel(cols, 200)
#    kernel_y = cv2.getGaussianKernel(rows, 200)
#    kernel = kernel_y * kernel_x.T
#    mask = kernel / kernel.max()
#    vignette = frame * mask[..., np.newaxis]
#    return cv2.convertScaleAbs(vignette)
#
## 14. Lomo Effect
#def lomo_effect(frame):
#    vignette = vignette_effect(frame)
#    frame = cv2.convertScaleAbs(frame, alpha=1.5, beta=0)
#    return cv2.addWeighted(frame, 0.7, vignette, 0.3, 0)
#
## 15. Posterize Effect
#def posterize_effect(frame):
#    return cv2.convertScaleAbs(frame, alpha=0.5, beta=50)
#
## 16. Glow Effect
#def glow_effect(frame):
#    blurred = cv2.GaussianBlur(frame, (21, 21), 0)
#    return cv2.addWeighted(frame, 0.5, blurred, 0.5, 0)
#
## 17. Color Shift
#def color_shift(frame):
#    shift_value = 50
#    frame[:, :, 0] = cv2.add(frame[:, :, 0], shift_value)
#    frame[:, :, 1] = cv2.add(frame[:, :, 1], shift_value)
#    frame[:, :, 2] = cv2.add(frame[:, :, 2], shift_value)
#    return cv2.convertScaleAbs(frame)
#
## 18. Haze Effect
#def haze_effect(frame):
#    overlay = frame.copy()
#    overlay[:, :, 0] = cv2.add(overlay[:, :, 0], 50)
#    overlay[:, :, 1] = cv2.add(overlay[:, :, 1], 50)
#    overlay[:, :, 2] = cv2.add(overlay[:, :, 2], 50)
#    return cv2.addWeighted(frame, 0.7, overlay, 0.3, 0)
#
## 19. Saturate (High Saturation)
#def saturate_effect(frame):
#    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
#    hsv[:, :, 1] = hsv[:, :, 1] * 1.5
#    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
#
## 20. Solarize Effect
#def solarize_effect(frame):
#    return cv2.bitwise_not(frame)

# Initial filter (Sepia)

current_filter = apply_sepia

flip_mode = 1

state = 0

# Open the camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Unable to access the camera.")
    exit()

# Path to save captured images
save_path = '/Users/tanekanz/Codespace/python/captured_images'
if not os.path.exists(save_path):
    os.makedirs(save_path)

while True:
    # Capture a frame from the camera
    ret, frame = cap.read()
    if not ret:
        print("Error: Unable to capture video.")
        break
    
    if flip_mode is not None:
        frame = cv2.flip(frame, flip_mode)

    # Apply selected filter
    filtered_frame = current_filter(frame)

    # Display the filtered frame
    cv2.imshow("Filtered Camera Feed", filtered_frame)

    # Key press for changing filters or capturing an image:
    key = cv2.waitKey(1) & 0xFF
    if key == ord('1'):
        current_filter = apply_sepia
        print("Sepia tone filter applied.")
    elif key == ord('2'):
        current_filter = apply_2
        print("2 filter applied.")
    elif key == ord('3'):
        current_filter = apply_3
        print("3 filter applied.")
    elif key == ord('4'):
        current_filter = apply_4
        print("4 filter applied.")
        state = 0
    elif key == ord('5'):
        if state == 0 :
            filter = apply_5
            state = 1
            print('sent')
            
        print("5 filter applied.")

#    elif key == ord('3'):
#        current_filter = pixelate
#        print("Pixelation filter applied.")
#    elif key == ord('4'):
#        current_filter = cartoon_effect
#        print("Cartoon effect applied.")
#    elif key == ord('5'):
#        current_filter = night_vision
#        print("Night vision filter applied.")
#    elif key == ord('6'):
#        current_filter = warm_tone
#        print("Warm tone filter applied.")
#    elif key == ord('7'):
#        current_filter = cool_tone
#        print("Cool tone filter applied.")
#    elif key == ord('8'):
#        current_filter = vintage_effect
#        print("Vintage effect applied.")
#    elif key == ord('9'):
#        current_filter = black_and_white
#        print("Black and white filter applied.")
#    elif key == ord('0'):
#        current_filter = negative_film
#        print("Negative film filter applied.")
#    elif key == ord('w'):
#        current_filter = sketch_effect
#        print("Sketch effect applied.")
##    elif key == ord('e'):
##        current_filter = oil_painting_effect
##        print("Oil painting effect applied.")
#    elif key == ord('r'):
#        current_filter = vignette_effect
#        print("Vignette effect applied.")
#    elif key == ord('t'):
#        current_filter = lomo_effect
#        print("Lomo effect applied.")
#    elif key == ord('y'):
#        current_filter = posterize_effect
#        print("Posterize effect applied.")
#    elif key == ord('u'):
#        current_filter = glow_effect
#        print("Glow effect applied.")
#    elif key == ord('i'):
#        current_filter = color_shift
#        print("Color shift effect applied.")
#    elif key == ord('o'):
#        current_filter = haze_effect
#        print("Haze effect applied.")
#    elif key == ord('p'):
#        current_filter = saturate_effect
#        print("Saturation effect applied.")
#    elif key == ord('a'):
#        current_filter = solarize_effect
#        print("Solarize effect applied.")
    elif key == ord(' '):  # Spacebar to capture image
        # Generate a filename based on the current time
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = os.path.join(save_path, f"captured_{timestamp}.jpg")
        
        # Save the captured image to the specified path
        cv2.imwrite(filename, filtered_frame)
        print(f"Image captured and saved as {filename}")
    elif key == ord('q'):
        break  # Exit the loop on 'q' key press

# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
