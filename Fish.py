import bpy
import math

# =============================================
# BEHAVIOR PARAMETERS
# Each state has: amplitude, frequency, speed
# =============================================
BEHAVIORS = {
    "swim": {"amplitude": 0.15, "frequency": 2.0, "speed": 1.0},
    "turn": {"amplitude": 0.40, "frequency": 1.0, "speed": 0.5},
    "flee": {"amplitude": 0.25, "frequency": 4.0, "speed": 2.0},
}

# =============================================
# CLASS 1 - Stores the current behavior state
# =============================================
class FishAnimState(bpy.types.PropertyGroup):
    state: bpy.props.EnumProperty(
        name="Behavior State",
        items=[
            ("swim", "Swim", "Normal swimming"),
            ("turn", "Turn", "Sharp turning"),
            ("flee", "Flee", "Fast escape"),
        ],
        default="swim"
    )

# =============================================
# CLASS 2 - Creates the UI panel in the sidebar
# =============================================
class FISH_PT_panel(bpy.types.Panel):
    bl_label = "Fish Behavior"
    bl_idname = "FISH_PT_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Fish"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Select Behavior:")
        layout.prop(context.scene.fish_anim, "state", expand=True)

# =============================================
# ANIMATION FUNCTION - runs every frame
# =============================================
def animate_fish(scene):
    armature = bpy.data.objects.get("Armature")
    if not armature:
        print("Armature not found!")
        return

    state = scene.fish_anim.state
    params = BEHAVIORS[state]
    time = scene.frame_current * 0.05 * params["speed"]

    head_bone = armature.pose.bones.get("Bone")
    if not head_bone:
        print("Head bone not found!")
        return

    wave = math.sin(time * params["frequency"] * math.pi)
    head_bone.location.x = wave * params["amplitude"]

    # TURN - rotate the whole armature slowly
    if state == "turn":
        armature.rotation_euler[2] += 0.02
    else:
        pass

# =============================================
# REGISTER - tells Blender about our classes
# =============================================
def register():
    bpy.utils.register_class(FishAnimState)
    bpy.utils.register_class(FISH_PT_panel)
    bpy.types.Scene.fish_anim = bpy.props.PointerProperty(type=FishAnimState)
    bpy.app.handlers.frame_change_pre.clear()
    bpy.app.handlers.frame_change_pre.append(animate_fish)
    print("Fish animation loaded!")

def unregister():
    bpy.utils.unregister_class(FishAnimState)
    bpy.utils.unregister_class(FISH_PT_panel)
    del bpy.types.Scene.fish_anim

register()