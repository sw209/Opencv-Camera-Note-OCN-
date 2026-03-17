import cv2 as cv
import os
import sys
from datetime import datetime

def main():

    # 기본 카메라
    source = 0

    # 실행 인자로 카메라 주소 받기
    if len(sys.argv) > 1:
        source = sys.argv[1]

    cap = cv.VideoCapture(source)

    if not cap.isOpened():
        print("카메라를 열 수 없습니다.")
        return

    width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv.CAP_PROP_FPS)

    if fps <= 1 or fps != fps:
        fps = 20.0

    os.makedirs("outputs", exist_ok=True)

    fourcc = cv.VideoWriter_fourcc(*'mp4v')

    writer = None
    recording = False
    brightness = 0

    print("Space : 녹화 시작/중지")
    print("b : 밝기 증가")
    print("n : 밝기 감소")
    print("ESC : 종료")

    while True:

        ret, frame = cap.read()

        if not ret:
            print("프레임을 읽을 수 없습니다.")
            break

        # 밝기 조절
        frame = cv.convertScaleAbs(frame, alpha=1.0, beta=brightness)

        display = frame.copy()

        mode = "RECORD" if recording else "PREVIEW"
        color = (0,0,255) if recording else (0,255,0)

        cv.putText(display, mode, (20,40),
                   cv.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        if recording:
            cv.circle(display, (width-30,30), 10, (0,0,255), -1)
            writer.write(frame)

        cv.putText(display, f"Brightness: {brightness}", (20,80),
                   cv.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

        cv.imshow("Video Recorder", display)

        key = cv.waitKey(1) & 0xFF

        if key == 27:
            break

        elif key == 32:

            recording = not recording

            if recording:

                now = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"outputs/record_{now}.mp4"

                writer = cv.VideoWriter(
                    filename,
                    fourcc,
                    fps,
                    (width, height)
                )

                print("녹화 시작")

            else:

                if writer is not None:
                    writer.release()
                    writer = None

                print("녹화 종료")

        elif key == ord('b'):
            brightness += 10

        elif key == ord('n'):
            brightness -= 10

    cap.release()

    if writer is not None:
        writer.release()

    cv.destroyAllWindows()

if __name__ == "__main__":
    main()