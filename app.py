import flet as ft
import time
import threading
import math
from config import COLORS_WORK, COLORS_BREAK, SHADOW_WORK, SHADOW_BREAK
from notifications import NotificationManager
import ui_components as ui

class HyperTimer(ft.Stack):
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.expand = True
        
        # Logic State
        self.work_min = 60
        self.break_min = 15
        self.total_seconds = self.work_min * 60
        self.current_seconds = float(self.total_seconds)
        self.is_work_mode = True
        self.is_active = False 
        self.is_paused = False 
        self.timer_thread = None
        
        self.custom_notifications = [] 

        # --- UI Components ---
        self.background_void = ui.create_background_void()
        self.water_column = ui.create_water_column(COLORS_WORK, SHADOW_WORK)
        self.water_wrapper = ft.Container(
            content=self.water_column,
            alignment=ft.alignment.bottom_center,
            expand=True
        )

        self.timer_text = ui.create_timer_text()
        self.status_text = ui.create_status_text()

        self.input_work, self.input_break = ui.create_time_inputs()
        self.input_notif_time, self.input_notif_msg, self.btn_add_notif = ui.create_notif_inputs(self.add_notification)
        
        self.notif_list_view = ft.ListView(
            height=100, spacing=10, padding=10, auto_scroll=True
        )

        self.settings_container = ft.Column(
            controls=[
                ft.Row([self.input_work, self.input_break], alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=10),
                ft.Row([self.input_notif_time, self.input_notif_msg, self.btn_add_notif], alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(
                    content=self.notif_list_view,
                    bgcolor="black54", border_radius=10, height=120,
                    padding=5
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            animate_opacity=500, 
        )

        self.btn_toggle = ui.create_main_button(self.handle_main_button)
        self.btn_stop = ui.create_stop_button(self.stop_timer)

        self.main_layout = ft.Column(
            controls=[
                ft.Container(height=80),
                self.status_text,
                ft.Container(height=20),
                self.timer_text,
                ft.Container(height=60),
                self.settings_container, 
                ft.Container(height=40),
                self.btn_toggle,
                ft.Container(height=20),
                self.btn_stop, 
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            scroll=ft.ScrollMode.HIDDEN
        )

        self.controls = [
            self.background_void, 
            self.water_wrapper,   
            ft.Container(content=self.main_layout, alignment=ft.alignment.center) 
        ]

    # --- Logic ---

    def add_notification(self, e):
        try:
            trigger_time = float(self.input_notif_time.value)
            msg = self.input_notif_msg.value
            
            if trigger_time > 0 and msg:
                self.custom_notifications.append({'time': trigger_time, 'msg': msg, 'triggered': False})
                
                self.notif_list_view.controls.append(
                    ft.Container(
                        content=ft.Row([
                            ft.Icon("bolt", color="blue400", size=14),
                            ft.Text(f"T+{trigger_time}m: {msg}", size=12, color="white70"),
                        ]),
                        bgcolor="white10", padding=5, border_radius=5
                    )
                )
                self.input_notif_time.value = ""
                self.input_notif_msg.value = ""
                self.update()
        except ValueError:
            pass 

    def format_time(self, seconds):
        d_secs = math.ceil(seconds)
        mins, secs = divmod(d_secs, 60)
        return f"{mins:02d}:{secs:02d}"

    def handle_main_button(self, e):
        if not self.is_active:
            self.start_timer()
        elif self.is_active and not self.is_paused:
            self.pause_timer()
        elif self.is_active and self.is_paused:
            self.resume_timer()

    def start_timer(self):
        try:
            w_min = int(self.input_work.value)
            b_min = int(self.input_break.value)
        except ValueError:
            self.status_text.value = "INPUT ERROR"
            self.update()
            return

        self.work_min = w_min
        self.break_min = b_min
        
        self.total_seconds = (self.work_min if self.is_work_mode else self.break_min) * 60
        self.current_seconds = float(self.total_seconds)
        
        self.is_active = True
        self.is_paused = False
        
        # Apply Colors
        target_colors = COLORS_WORK if self.is_work_mode else COLORS_BREAK
        target_shadow = SHADOW_WORK if self.is_work_mode else SHADOW_BREAK
        
        self.water_column.gradient.colors = target_colors
        self.water_column.shadow.color = target_shadow
        
        self.btn_toggle.text = "PAUSE"
        self.status_text.value = "FOCUS" if self.is_work_mode else "REST"
        
        self.settings_container.opacity = 0
        self.settings_container.visible = False
        self.btn_stop.opacity = 1
        self.btn_stop.disabled = False

        if self.timer_thread is None or not self.timer_thread.is_alive():
            self.timer_thread = threading.Thread(target=self.run_timer_loop, daemon=True)
            self.timer_thread.start()
        
        self.update()

    def pause_timer(self):
        self.is_paused = True
        self.btn_toggle.text = "RESUME"
        self.status_text.value = "PAUSED"
        self.timer_text.opacity = 0.5 
        self.update()

    def resume_timer(self):
        self.is_paused = False
        self.btn_toggle.text = "PAUSE"
        self.status_text.value = "FOCUS" if self.is_work_mode else "REST"
        self.timer_text.opacity = 1
        self.update()

    def stop_timer(self, e=None):
        self.is_active = False
        self.is_paused = False
        self.current_seconds = float(self.total_seconds)
        
        self.btn_toggle.text = "START FOCUS"
        self.status_text.value = "READY"
        
        self.settings_container.visible = True
        self.settings_container.opacity = 1
        self.btn_stop.opacity = 0
        self.btn_stop.disabled = True
        self.water_column.height = 800 
        self.timer_text.opacity = 1
        self.timer_text.value = "00:00"
        
        self.update()

    def run_timer_loop(self):
        last_time = time.time()
        
        while self.is_active and self.current_seconds > 0:
            if not self.is_paused:
                now = time.time()
                dt = now - last_time
                last_time = now
                
                self.current_seconds -= dt
                if self.current_seconds < 0: self.current_seconds = 0
                
                # 1. Calculate Fluid
                progress = self.current_seconds / self.total_seconds
                water_height = 800 * progress
                self.water_column.height = water_height
                
                # 2. Update Text
                self.timer_text.value = self.format_time(self.current_seconds)
                
                # 3. Breathing Effect
                int_sec = int(self.current_seconds)
                if int_sec % 2 == 0:
                    self.timer_text.scale = 1.02
                else:
                    self.timer_text.scale = 1.0

                # 4. Check Notifications (ONLY IN WORK MODE)
                if self.is_work_mode:
                    elapsed_minutes = (self.total_seconds - self.current_seconds) / 60
                    for notif in self.custom_notifications:
                        if elapsed_minutes >= notif['time'] and not notif['triggered']:
                            NotificationManager.send_notification(self.page, "REMINDER", notif['msg'])
                            notif['triggered'] = True

                self.update()
                time.sleep(0.016)
            else:
                last_time = time.time()
                time.sleep(0.1)

        if self.current_seconds <= 0 and self.is_active:
            self.switch_mode()

    def switch_mode(self):
        just_finished_work = self.is_work_mode

        if just_finished_work:
            self.is_work_mode = False 
            self.total_seconds = self.break_min * 60
            self.current_seconds = float(self.total_seconds)
            
            self.status_text.value = "REST"
            NotificationManager.send_notification(self.page, "Done", "Relax.")
            
            self.water_column.gradient.colors = COLORS_BREAK
            self.water_column.shadow.color = SHADOW_BREAK
            
            self.water_column.height = 800
            self.timer_text.value = self.format_time(self.current_seconds)
            self.btn_toggle.text = "START BREAK"
            
            self.update()
            
        else:
            self.is_work_mode = True 
            NotificationManager.send_notification(self.page, "Cycle Complete", "Ready for next session.")
            
            self.custom_notifications.clear()
            self.notif_list_view.controls.clear()
            
            self.stop_timer()
