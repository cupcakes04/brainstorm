# VLA (vision-language-action)

Models that take camera images and language and output robot actions.

## Policy

- **Plain words:** the rule for "given what I see now, what do I do next?"
- **Technical:** a function π(a | o). The observation o is images, joint readings and the instruction; the output a is the action. It can be deterministic or sampled.
- VLM: vision + text → text. VLA: vision + text (+ robot state) → action.

## Worked example: SO-101 arm

A cheap hobby arm: 5 joints plus a gripper, so 6 numbers. The values below are made up to show the shape.

```
 top camera ──┐
 wrist camera ┤
 joint state ─┼─> VLA ─> action chunk (50 steps x 6) ─> servo controllers ─> arm
 instruction ─┘   ^                                                           |
                  └──────────── new images and joint readings ────────────────┘
```

**Input**

- Images: one from above (cube and bowl on the table), one from the wrist (what the gripper sees)
- State, read from the servo encoders, not from vision (degrees; gripper 0 to 100):
  `[pan 2, lift -35, elbow 60, wrist_flex 20, wrist_roll 0, gripper 80]`
- Text: `"put the red cube in the bowl"`

**Output:** target positions, no words.

| step | pan | lift | elbow | wrist_flex | wrist_roll | gripper |
|-----:|----:|-----:|------:|-----------:|-----------:|--------:|
| 1    | 3   | -34  | 59    | 20         | 0          | 80      |
| 2    | 4   | -33  | 58    | 21         | 0          | 80      |
| ...  |     |      |       |            |            |         |
| 50   | 25  | -5   | 35    | 40         | 0          | 80      |

## Control loop

Receding horizon, as in MPC: predict 50 steps, execute some, observe again, predict a new 50. Some systems blend overlapping chunks to smooth the motion.

Unlike MPC or MPPI, the VLA has no explicit dynamics model, cost function or trajectory sampling. The sequence comes from the network, learned from demonstrations.

## Action format

There is no standard across models: joint targets, or a gripper pose change (position, rotation, open/close) that inverse kinematics turns into joint angles. For one trained model the layout is fixed.

Speed, acceleration and trajectory generation can be left to a deterministic controller.

## The gap

Models such as OpenVLA and π0 are pretrained on many robots, but usually still need fine-tuning on a new arm.

Open question: can a model drive an arm it has never seen, with no new demonstrations?

- Gripper-pose output plus inverse kinematics (from the URDF) covers part of this, within what the arm can reach
- Related work: [LAP](https://arxiv.org/abs/2602.10556), [morphology embedding](https://arxiv.org/abs/2603.00182)
- Still unclear: how well depth and 3D position are judged from camera images
