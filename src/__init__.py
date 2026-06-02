# Windows에서 실행하는 코드입니다.
import cv2
from flask import Flask, Response

app = Flask(__name__)
# 0은 Windows의 기본 웹캠 번호
cap = cv2.VideoCapture(0)


def gen_frames():
    while True:
        success, frame = cap.read()
        if not success:
            break
        else:
            # 압축률을 조절하여 네트워크 지연 최소화
            ret, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
            frame = buffer.tobytes()
            yield (
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n"
            )


@app.route("/video_feed")
def video_feed():
    return Response(
        gen_frames(), mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    # 0.0.0.0으로 열어야 WSL에서 접근 가능합니다.
    app.run(host="0.0.0.0", port=5000)