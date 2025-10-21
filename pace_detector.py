#!/usr/bin/env python
# -*- coding: utf-8 -*-

import cv2
import mediapipe as mp
import numpy as np
import time

# =========================================
# 🧩 Mediapipe Pose 초기화
# =========================================
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    enable_segmentation=False,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# =========================================
# 📸 카메라 / 동영상 연결
# =========================================
cap = cv2.VideoCapture(0)
# cap = cv2.VideoCapture("walk.mp4")   # 동영상 파일 사용 시

print("📷 Pace Detector 시작 — ESC를 눌러 종료합니다.")

prev_time = time.time()
prev_y = None
speeds = []

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("⚠️ 프레임을 읽지 못했습니다. 카메라 연결을 확인하세요.")
        break

    image = cv2.flip(image, 1)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(image_rgb)

    # 포즈 감지 결과 시각화
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            mp_styles.get_default_pose_landmarks_style()
        )

        # 중심점(엉덩이 중간점) 추출
        landmarks = results.pose_landmarks.landmark
        left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP.value]
        right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value]

        # 화면상 중심 Y 좌표 계산
        center_y = (left_hip.y + right_hip.y) / 2

        # 시간 기반 속도 계산
        curr_time = time.time()
        dt = curr_time - prev_time
        prev_time = curr_time

        if prev_y is not None and dt > 0:
            dy = abs(center_y - prev_y)
            speed = dy / dt
            speeds.append(speed)

            # 평균 속도 계산
            avg_speed = np.mean(speeds[-10:]) if len(speeds) >= 10 else np.mean(speeds)
            cv2.putText(image, f"Speed: {avg_speed:.3f} (norm.)", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

        prev_y = center_y

    cv2.imshow('🏃 MediaPipe Pace Detector', image)

    # ESC 키로 종료
    if cv2.waitKey(5) & 0xFF == 27:
        print("👋 종료합니다.")
        break

# =========================================
# 🔚 종료 처리
# =========================================
cap.release()
cv2.destroyAllWindows()
