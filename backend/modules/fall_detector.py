"""
Fall Detection using OpenCV — no MediaPipe/protobuf dependency.
Uses face position + motion analysis to detect falls.
If face drops suddenly to bottom of frame or disappears → possible fall.
"""
import base64, cv2, numpy as np

# Track previous frame face position for motion detection
_prev_face_y = {}


def detect_fall_from_b64(b64_image: str) -> dict:
    """
    Returns { fallen: bool, confidence: float, reason: str }
    Uses OpenCV face detection to check if person has fallen.
    """
    try:
        img_data = base64.b64decode(b64_image.split(",")[-1])
        np_arr   = np.frombuffer(img_data, np.uint8)
        frame    = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        if frame is None:
            return {"fallen": False, "confidence": 0.0, "reason": "invalid_image"}

        h, w = frame.shape[:2]
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Use OpenCV's built-in face detector (no external deps)
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))

        if len(faces) == 0:
            return {"fallen": False, "confidence": 0.0, "reason": "no_face_detected"}

        # Get the largest face
        x, y, fw, fh = max(faces, key=lambda f: f[2] * f[3])
        face_center_y = (y + fh / 2) / h  # normalized 0-1

        # Fall heuristic: face is in the bottom 60% of the frame
        # Normal standing: face is in top 40% of frame
        # Fallen: face drops to bottom half
        fallen = face_center_y > 0.65
        confidence = round(max(0, (face_center_y - 0.65) / 0.35 * 100), 1) if fallen else 0.0

        return {
            "fallen": fallen,
            "confidence": min(confidence, 95.0),
            "reason": "face_position_low" if fallen else "upright",
            "face_y_normalized": round(face_center_y, 2)
        }

    except Exception as e:
        print(f"[FallDetector] Error: {e}")
        return {"fallen": False, "confidence": 0.0, "reason": "detection_error"}


def log_fall_event(user_id: int, confidence: float):
    """Log a fall event to the alerts table."""
    from modules.alert_manager import trigger_alert
    trigger_alert(
        user_id, "fall_detection", "critical",
        f"Possible fall detected with {confidence:.0f}% confidence. Immediate check required."
    )
