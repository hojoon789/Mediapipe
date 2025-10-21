# 🧠 MediaPipe 실시간 비전 프로젝트

이 프로젝트는 **Google MediaPipe**를 활용해 다음 세 가지 실시간 비전 기능을 구현합니다:

1. 🖐️ **손 인식 (Hand Detection)**
2. 🏃‍♂️ **보행 속도 추정 (Pace Detection)**
3. 🪞 **셀피 배경 분리 (Selfie Segmentation)**

각 스크립트는 OpenCV 카메라 스트림을 기반으로 동작하며,  
MediaPipe의 다양한 솔루션을 실시간으로 활용하는 예시입니다.

---

## 📁 파일 구성

| 파일명 | 기능 | 설명 |
|--------|------|------|
| `hand_detector.py` | 🖐️ 손 인식 | 손의 랜드마크(관절 포인트) 검출 및 시각화 |
| `pace_detector.py` | 🏃‍♂️ 보행 속도 | 엉덩이 중심 이동량을 기반으로 상대 속도 계산 |
| `selfie_segmentation.py` | 🪞 배경 분리 | 인물과 배경을 분리하고, 배경을 블러 처리 |

---

## ⚙️ 환경 설정

### 1️⃣ 필수 패키지 설치
```bash
pip install opencv-python mediapipe numpy
