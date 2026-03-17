# OCN - OpenCV Camera Note

Python과 OpenCV를 이용해 구현한 간단한 비디오 레코더 프로그램입니다.  
웹캠 또는 IP 카메라 스트림을 화면에 출력하고, 영상을 녹화하여 파일로 저장할 수 있습니다.

## 기능

- 실시간 카메라 화면 출력
- Preview / Record 모드 전환
- 녹화 중 빨간 표시 출력
- 영상 파일 저장
- 밝기 조절 기능
- IP 카메라 주소 입력 지원

- ## 조작

- `Space` : 녹화 시작 / 종료
- `b` : 밝기 증가
- `n` : 밝기 감소
- `ESC` : 프로그램 종료

## 실행

명령 프롬포트 터미널에서 해당 커맨드 실행

- 웹 캠으로 실행
python video_recorder.py
- IP 주소 등으로 카메라 사용
python video_recorder.py http://IP_ADDRESS:PORT/video

## 프로그램 실행화면


![Program Screenshot](test1.png)

![Program Screenshot](test2.png)

출처 : 공공데이터 포털 충남 천안시 CCTV
