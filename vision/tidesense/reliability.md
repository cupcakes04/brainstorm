# Reliability and tuning

## Calibration steps

1. Calibrate the cameras.
2. Measure IMU noise (Allan analysis).
3. Calibrate camera and IMU together (Kalibr).

The repo has tools for this. The bundled calibration is for the authors' test board, so another board needs its own.

## The project's own accuracy tests

SchurVINS replaying a public drone-racing flight (UZH-FPV indoor_forward_6, fisheye camera) on a **host PC**, compared with reference positions over about 30 s:

| Setup | Position error (ATE RMSE) |
|---|---|
| SchurVINS, original settings | 23.45 m |
| IMU noise settings matched to the data | 0.81 m |
| Matched settings plus code changes | 0.49 m |
| OpenVINS, same frames | 0.24 m |

On an easier room sequence (TUM-VI room1), SchurVINS got about 0.16 m. These are not predictions of TideSense's indoor accuracy.

Source: [FPV diagnosis notes](https://github.com/HumpbackLab/tidesense/blob/master/scripts/vio-compare/probes/fpv-diagnosis/VALIDATION.md)

## Caveats

- It can fail quietly: in one diagnostic run it reported tracking on every frame while drifting badly.
- A board speed test on 18 September processed about 16 of 20 image pairs per second, with placeholder calibration. It does not show accuracy, and may be out of date. ([source](https://github.com/HumpbackLab/tidesense/blob/master/scripts/schurvins/bench/live-imu-all-on-20260918.md))
- A live check recorded with the 18 October work failed to initialise: too few points could be triangulated.
- No board accuracy figure against a known path turned up in the notes searched (not every file was read).
- Blank walls, darkness, heavy motion blur and vibration hurt it, however well it is tuned.
- SLAM can correct drift on revisiting a place, but does not rescue lost tracking and adds load.
- A [2026 preprint](https://arxiv.org/pdf/2609.18628) on underground conditions found SchurVINS resilient to IMU noise but very sensitive to camera-to-IMU calibration errors.
- The [SchurVINS paper](https://arxiv.org/abs/2312.01616) reports beating other methods on standard datasets. That is not proof for this board.

## My doubts

Complex sensor fusion on modest hardware may not perform well even after tuning, needs expertise, and may have a low ceiling.

## Suggested first test

Calibrate, walk a loop, and see how far from the start it says you ended up. Try OpenVINS as well as SchurVINS.
