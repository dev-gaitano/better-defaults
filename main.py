import bpy

addon_keymaps = []


class VIEW3D_MT_better_edit_menu(bpy.types.Menu):
    bl_idname = "VIEW3D_MT_better_edit_menu"
    bl_label = "Better edit menu"

    # Draw pie menu
    def draw(self, context):
        layout = self.layout
        pie = layout.menu_pie()

        # Add pie buttons
        pie.operator("mesh.select_mode", text="Vertex", icon="VERTEXSEL").type = "VERT"
        pie.operator("mesh.select_mode", text="Edge", icon="EDGESEL").type = "EDGE"
        pie.operator("mesh.select_mode", text="Face", icon="FACESEL").type = "FACE"
        pie.operator(
            "object.mode_set", text="Object Mode", icon="OBJECT_DATAMODE"
        ).mode = "OBJECT"
        pie.separator()
        pie.separator()
        col = pie.column()
        col.operator("view3d.toggle_xray", text="Occlude", icon="XRAY")
        col.operator("mesh.remove_doubles", text="Merge By Distance")


# Register plugin
def register():
    bpy.utils.register_class(VIEW3D_MT_better_edit_menu)

    wm = bpy.context.window_manager
    kc = wm.keyconfigs.addon

    if kc:
        km = kc.keymaps.new(name="Mesh", space_type="EMPTY")

        kmi = km.keymap_items.new("wm.call_menu_pie", type="TAB", value="PRESS")

        kmi.properties.name = "VIEW3D_MT_better_edit_menu"

        addon_keymaps.append((km, kmi))


def unregister():
    for km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)

    addon_keymaps.clear()

    bpy.utils.unregister_class(VIEW3D_MT_better_edit_menu)


if __name__ == "__main__":
    register()
