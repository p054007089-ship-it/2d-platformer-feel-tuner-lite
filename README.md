# 2D Platformer Feel Tuner Lite — Coyote Time, Jump Buffer & Variable Jump (Godot 4 + Unity)

[![License: MIT](https://img.shields.io/badge/License-MIT-brightgreen.svg)](LICENSE)
[![Engines: Godot 4 + Unity 2D](https://img.shields.io/badge/Engines-Godot_4_%7C_Unity_2D-blue.svg)](#quick-start)

A tiny, dependency-free jump-feel module for 2D platformers. Instead of guessing gravity and jump speed, you **describe the jump you want** (height in pixels or units and time to the apex) and the module derives the physics for you, then adds the three forgiveness mechanics players actually feel: **coyote time**, **jump buffering**, and a **variable jump cut**.

<p align="center">
  <strong><a href="https://p054007089.itch.io/2d-platformer-feel-tuner-lab" target="_blank" rel="noopener">▶ Play the Free Browser Feel Lab on itch.io (Zero Signup)</a></strong>
  &nbsp;&middot;&nbsp;
  <a href="https://hocheung5.gumroad.com/l/2d-platformer-feel-tuner-lab/LAUNCH" target="_blank" rel="noopener">Pro Pack: 10 Presets + Full Controllers ($4.99 w/ Code LAUNCH, Reg. $6.99)</a>
</p>

<p align="center"><a href="https://p054007089.itch.io/2d-platformer-feel-tuner-lab" target="_blank" rel="noopener"><img src="https://img.itch.zone/aW1nLzM1MDA2ODEzLmdpZg==/original/EaPpdF.gif" alt="2D Platformer Feel Tuner Animated Preview" width="630" /></a></p>

## The Math

```text
gravity       = 2 * jump_height / (time_to_apex ^ 2)
jump_velocity = 2 * jump_height / time_to_apex
```

Pick a jump height and how long the player should take to reach the top. Gravity and launch speed follow, so changing one number never silently breaks the other.

## What Is Included (MIT)

| File | Engine | What It Does |
| :--- | :--- | :--- |
| `coyote_buffer_jump.gd` | Godot 4.x `CharacterBody2D` | Derived gravity, coyote time, jump buffer, variable jump cut |
| `CoyoteBufferJump.cs` | Unity 2D `Rigidbody2D` | Same logic for Unity |

## Quick Start

1. Godot 4: attach `coyote_buffer_jump.gd` to a `CharacterBody2D` and map input actions `jump`, `move_left`, `move_right`.
2. Unity: add `CoyoteBufferJump` to a `Rigidbody2D`, assign a ground-check transform and layer mask.
3. Tune `jump_height`, `time_to_apex`, `coyote_time` and `jump_buffer` live.

## Free Lite vs. Optional Pro Pack

| Capability | This Free Repo (MIT) | [Pro Pack ($4.99 w/ `LAUNCH`, Reg. $6.99)](https://hocheung5.gumroad.com/l/2d-platformer-feel-tuner-lab/LAUNCH) |
| :--- | :---: | :---: |
| Derived gravity, coyote time, jump buffer, jump cut | Included | Included |
| 10 generic feel presets (Crisp Precision, Snappy Action, Heavy Weighted, Ice, Zero-G and more) | — | **Included** |
| Wall jump, dash, apex hang, corner correction, camera shake and hit-stop | — | **Included** |
| Offline Pro HTML lab with live trajectory arc | Free browser lab only | **Included** |

## Verification Note

Scripts are written to Godot 4.x and Unity 2D specifications; they are not executed inside a live editor in this repository. AI coding and documentation assistants were used during authoring. Released under the MIT License.
