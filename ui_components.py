import flet as ft

def create_background_void():
    return ft.Container(
        expand=True,
        bgcolor="#000000", 
    )

def create_water_column(colors, shadow_color):
    return ft.Container(
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_center,
            end=ft.alignment.bottom_center,
            colors=colors
        ),
        animate=None, 
        border_radius=ft.border_radius.only(top_left=40, top_right=40),
        height=800, 
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=30,
            color=shadow_color, 
            offset=ft.Offset(0, -5),
            blur_style=ft.ShadowBlurStyle.NORMAL,
        )
    )

def create_timer_text():
    return ft.Text(
        value="00:00",
        size=90,
        weight=ft.FontWeight.W_100,
        color="white",
        font_family="Roboto Mono",
        animate_scale=ft.Animation(100, ft.AnimationCurve.EASE_OUT)
    )

def create_status_text():
    return ft.Text(
        value="READY",
        size=16,
        weight=ft.FontWeight.NORMAL,
        color="white54",
        text_align=ft.TextAlign.CENTER,
        animate_opacity=300,
        style=ft.TextStyle(letter_spacing=2)
    )

def create_time_inputs():
    input_work = ft.TextField(
        label="WORK", value="60", width=100,
        text_align=ft.TextAlign.CENTER, 
        text_style=ft.TextStyle(weight=ft.FontWeight.BOLD, color="blue200"),
        border_color="blue900", cursor_color="white",
        bgcolor="white10", focused_border_color="blue400",
        label_style=ft.TextStyle(color="white24", size=10)
    )
    input_break = ft.TextField(
        label="BREAK", value="15", width=100,
        text_align=ft.TextAlign.CENTER, 
        text_style=ft.TextStyle(weight=ft.FontWeight.BOLD, color="teal200"),
        border_color="teal900", cursor_color="white",
        bgcolor="white10", focused_border_color="teal400",
        label_style=ft.TextStyle(color="white24", size=10)
    )
    return input_work, input_break

def create_notif_inputs(add_notif_callback):
    input_notif_time = ft.TextField(
        label="MIN", hint_text="20", width=80,
        text_align=ft.TextAlign.CENTER,
        border_color="white12", cursor_color="white",
        bgcolor="white10", text_style=ft.TextStyle(color="white"),
        label_style=ft.TextStyle(color="white24", size=10)
    )
    input_notif_msg = ft.TextField(
        label="REMINDER", hint_text="Drink Water", width=160,
        border_color="white12", cursor_color="white",
        bgcolor="white10", text_style=ft.TextStyle(color="white"),
        label_style=ft.TextStyle(color="white24", size=10)
    )
    btn_add_notif = ft.IconButton(
        icon="add", icon_color="blue400",
        on_click=add_notif_callback, tooltip="Add Trigger"
    )
    return input_notif_time, input_notif_msg, btn_add_notif

def create_main_button(callback):
    return ft.OutlinedButton(
        "START FOCUS",
        on_click=callback,
        style=ft.ButtonStyle(
            color="white", 
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=30),
            side=ft.BorderSide(1, "white24"),
            overlay_color="blue900"
        ),
        width=200
    )

def create_stop_button(callback):
    return ft.IconButton(
        icon="stop_circle_outlined",
        icon_color="red900",
        icon_size=40,
        on_click=callback,
        opacity=0, 
        animate_opacity=300,
        tooltip="Terminate Session"
    )
