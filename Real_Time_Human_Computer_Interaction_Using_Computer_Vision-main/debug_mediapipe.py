import mediapipe
print(f"Path: {mediapipe.__file__}")
print(f"Attributes: {dir(mediapipe)}")
try:
    print(f"Solutions: {mediapipe.solutions}")
except AttributeError as e:
    print(f"Error: {e}")
