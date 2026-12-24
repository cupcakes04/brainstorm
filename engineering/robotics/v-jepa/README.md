# V-JEPA 2 (Meta)

A video world model that predicts what happens next, used with a planner to control robots.

## What it does

- Predicts an embedding (a compact summary of the scene), not pixels
- Stage 1 learns from a very large amount of video with no actions. Stage 2 (V-JEPA 2-AC) learns how actions change the scene, from 62 hours of robot data
- Meta reports 65% to 80% success on picking and placing new objects in new places
- Struggles with long, multi-stage tasks
- 2.1 (March 2026) mainly improves spatial detail

## Worked example (illustrative): "cup onto the plate"

**Input:** current camera frame, gripper pose, and a photo of the goal. No text.

```
 frame + gripper pose ─> sample action sequences ─> world model imagines each ─> score: distance to goal embedding
          ^                                                                              |
          └──────────── execute the first action of the best one, observe again <────────┘
```

Each action is a small gripper move, about seven numbers.

## Compared with VLA and MPPI

- VLA: "here is what to do". V-JEPA 2: "here is what would happen", and a planner chooses
- It is MPC with a learned model. It does not replace MPPI with known dynamics: a new arm may still need action data, and joint limits, obstacles and smoothness are hard to express as distance to a goal photo
- A possible combination: learned model for prediction, explicit costs on top
- Frontier for world models, a building block more than a full robot brain

## Links

- [V-JEPA 2 announcement](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)
- [V-JEPA 2.1 paper](https://arxiv.org/abs/2603.14482)
- [Code](https://github.com/facebookresearch/vjepa2)
