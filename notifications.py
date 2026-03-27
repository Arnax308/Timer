import threading
from plyer import notification
import flet as ft

class NotificationManager:
    @staticmethod
    def send_notification(page: ft.Page, title: str, message: str):
        def trigger_system_notif():
            try:
                notification.notify(
                    title=title,
                    message=message,
                    app_name="HyperFocus",
                    timeout=10
                )
            except Exception as e:
                print(f"ERROR: Notification failed: {e}")

        # Run plyer in a separate thread to prevent the UI from freezing/stuttering
        threading.Thread(target=trigger_system_notif, daemon=True).start()
        
        # Update the UI (SnackBar)
        if page:
            page.snack_bar = ft.SnackBar(
                ft.Text(f"{title} • {message}", color="white", size=16),
                bgcolor="#1A237E",
                open=True
            )
            page.update()
