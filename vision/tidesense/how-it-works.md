# How TideSense works

## Layman version

Picture a small board with two eyes and an inner ear. It answers one question over and over: where am I, and which way am I facing? It does this without GPS.

Walking through a house, you know you moved because the furniture slides past. Two eyes tell you how far things are. The inner ear feels every tilt and shake. Together they give a good sense of motion.

## Parts (stereo board)

- SG2002 chip; Linux and VIO run on its Arm Cortex-A53.
- Two OV9281 global-shutter cameras, 50 mm apart.
- 6-axis IMU (accelerometer and gyroscope). The newer English README says it auto-detects SC7U22 (200 Hz) or LSM6DSO (208 Hz).
- 640x400 stereo images at about 20 Hz.
- The repo also has a monocular variant, TideSense Nano (Hi3516CV610).

## The pieces

- **IMU:** feels acceleration and rotation only. Fast, but its errors pile up.
- **Vision:** picks out distinctive points and tracks them from frame to frame. Close to optical flow, but it follows selected points.
- **Fusion:** the two are combined into a full 3D pose (x, y, z and orientation), not a 2D bird's-eye track.
- **Depth:** from how far a point shifts between the left and right images. No infrared or depth sensor. The repo also has separate tools that output depth in millimetres.
- **Software:** SchurVINS and OpenVINS, calibration tools, dataset recording, optional ROS 2 pose output.

## Odometry, not SLAM

- No map is needed or supplied. It starts at zero where it is switched on.
- It keeps a small set of tracked points only to work out motion.
- The README describes no reusable map or loop closure, so it drifts over time.
- To correct drift, feed its pose into a separate SLAM or localisation layer.
