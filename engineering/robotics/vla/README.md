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

## VLA with MPPI (notes from 2026-12-24, quick searches, papers only partly read)

Idea: the VLA proposes an action chunk, MPPI refines it. This has largely been tried.

- [PiJEPA](https://arxiv.org/abs/2603.25981): navigation; an Octo policy warm-starts MPPI over a learned JEPA world model
- [FlowMPC](https://arxiv.org/html/2606.16286): manipulation; a flow matching policy proposes, a world model and MPPI refine; reports gains over the policy alone
- [OmniGuide](https://arxiv.org/pdf/2603.10052): steers the VLA while it generates actions. Its comparison method (MPPI and a second optimiser with collision and joint limit costs, applied after the VLA) struggles when the VLA's proposal is badly unsafe
- [ProxPI](https://arxiv.org/pdf/2609.00941): warns against making the policy output the MPPI mean; keeps MPPI's own mean and adds a soft cost towards the policy
- Safety filters (control barrier functions) are another route, e.g. [noise-space correction](https://arxiv.org/html/2612.03665)

On a position-servo arm such as the SO-101, a known model mostly means kinematics, joint limits and speed limits. Obstacles still need 3D perception, for example from a depth camera.

## Frontier for now (as of 2026-12-24)

Robot foundation models: one pretrained model taking over many tasks, much as SAM 3 does in vision. Figures below are the makers' own claims.

- **[GR00T 2](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf)** (NVIDIA, 2026-11-09): a world-action model that predicts future frames and actions together. On 50 new dexterous tasks: 40% zero-shot, 95% after five demonstrations (tasks were chosen as ones it learns easily)
- **Skild S1** (Skild AI, August 2026): meant for any robot body; learns a task from one video, without fine-tuning
- Also in the running: π0.7 (Physical Intelligence), Gemini Robotics 2 (Google DeepMind), GEN-1.5 (Generalist)

## Where VLA is heading

World-action models (also called world-language-action) predict what the camera will see next along with the actions, where a plain VLA outputs only actions. GR00T 2 is one. [V-JEPA 2](../v-jepa/) is a related world model.

## If picking this up again

**Practical** (first step)
- Fine-tune SmolVLA on an SO-101 for one pick-and-place task, as the baseline

**Open questions**
- Can a model drive an arm it has never seen, with no new demonstrations?
- Which gives the better cost for the planner: a learned world model, known kinematics, or both?

**Experiment**
- Add an MPPI layer with obstacle and joint limit costs on the baseline. Compare using the VLA output as the MPPI mean against using it as a soft cost. Needs 3D perception of obstacles, for example a depth camera
