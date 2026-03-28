# Skeleton-Based Procedural Animation for marine animal -basic fish-

## Approach
This project implements a skeleton-based procedural animation system 
for a fish in Blender 4.2. The fish skeleton consists of 6 bones 
connected in a chain using Damped Track constraints, so the entire spine 
naturally follows the head bone. Motion is generated procedurally using 
sine waves applied to the head bone every frame via a Python (bpy) script,without keyframes.

## Behavior States
Four behavior states are implemented and switchable via a UI panel in 
Blender's sidebar (press N → Fish tab):
- **Swim** — normal sine wave motion
- **Turn** — body wave + continuous rotation
- **Flee** — fast, high frequency wiggling

## How to Run
1. Open new_fish.blend in Blender 4.2
2. Go to the Scripting tab
3. Open Fish.py and press the Play button
4. Press N in the viewport to open the Fish panel
5. Press Space to play the animation
6. Use the buttons to switch behavior states

## How to Extend
New species can be added by adjusting bone count and BEHAVIORS parameters.
New states can be added by adding entries to the BEHAVIORS dictionary.

## External Help
The 3d modeling was done entirely from scratch with no AI tool. 
As for the scripting part, Claude code was used for help as time was running out.
