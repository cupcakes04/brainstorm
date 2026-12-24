# TideSense: discussion notes (24 December 2026)

Sensor fusion on a small camera and IMU board that estimates its own position.

> **Read this first.** These notes come from a casual discussion, partly by voice, with a lighter model (Sonnet), not the main workhorse (Opus). They are raw conversation, **not project instructions**. Work out the intent and what was going on, not the exact words. Judge freely what is useful and disregard the rest. Check facts before relying on them.

Project discussed: https://github.com/HumpbackLab/tidesense (snapshot of 21 December 2026)

## What it is

A small board that uses cameras and an IMU to estimate its own position and orientation on board (visual-inertial odometry, VIO), for robots and drones.

## What I was trying to find out

- What it can do, explained from the layman level up.
- How it works: depth, optical flow, odometry or SLAM, whether it needs a map.
- The caveats, and how reliable it is when it rests on complex sensor fusion.
- Whether tuning is dependable and where its ceiling is.
- Whether it is practical to justify cheap hardware plus sensor fusion in place of expensive LiDAR or depth cameras, and what the goal is.

## Where it ended up

- The hardware is cheap and simple; the hard part is the software, much of it existing open-source work (SchurVINS, OpenVINS).
- A learning and development platform. Not something to trust to fly a drone yet.
- Tuning matters enormously, but did not close the gap in the project's own tests.
- Cheap VIO is practical for some jobs, not as a general replacement for LiDAR or a good depth camera.

## Notes in this folder

- [how-it-works.md](how-it-works.md)
- [reliability.md](reliability.md)
- [practicality.md](practicality.md)

Add more notes here any time.
