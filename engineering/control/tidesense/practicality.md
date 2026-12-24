# Practicality, cost and licences

## My question

Is it practical to justify low-cost hardware plus sensor fusion in place of expensive LiDAR or depth cameras? What is the goal? I am skeptical. My other view: the intent and design could carry over to other sensor fusion projects, whatever the hardware.

## When cheap VIO is enough

| Need | Enough? |
|---|---|
| How have I moved, over short runs | Often |
| Position that stays accurate for a long time | Only with drift correction (SLAM, markers, GPS) |
| Reliable obstacle distances and mapping | Not on this evidence |
| Darkness or blank walls | No; add LiDAR or another sensor |

Phones and headsets run VIO at huge scale, but their makers invest in per-unit factory calibration and continuous correction ([overview](https://raw.githubusercontent.com/changh95/visual-slam-roadmap/main/level-06-vio-vins/deployed-vio.md)). The hardware saving comes back as engineering cost, which pays off across many units more than for one hand-tuned robot.

## Prices seen (24 December 2026, not all verified as current)

- Livox Mid-360S LiDAR: EUR 772.95 including VAT ([shop](https://funduinoshop.com/en/robotics/livox-lidar/)).
- OAK-D Lite stereo camera: US$269 from July 2026 ([notice](https://store.roboflow.com/pages/pricing-change-oak-lite-oak-1)).
- UNIBIRD VIO module: US$399 ([announcement](https://www.digitimes.com/biz/news.asp?feed=15883)).
- Cost of a finished TideSense: not known.

## Licences and business

- Hardware design: CC BY-NC-SA 4.0, so no commercial use without permission or your own design.
- SchurVINS is GPLv3: shipping it means sharing source. No top-level licence file for the TideSense software was found.
- I doubted it is economically viable because it is open source. The pushback: open source alone does not kill a product, since people pay for assembled, calibrated, supported units. The licences and reliability are the bigger obstacles.

## Verdict

The README pitches it for development and research: learning the whole chain from hardware and drivers to calibration and tuning. "Cheap LiDAR substitute" is not a claim seen there. It makes sense where weight, power and cost matter and some drift is acceptable, such as a small indoor robot or a learning platform.
