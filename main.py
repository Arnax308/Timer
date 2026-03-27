import flet as ft
from app import HyperTimer
from config import WINDOW_WIDTH, WINDOW_HEIGHT

def main(page: ft.Page):
    page.title = "POMODORO TIMER"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = WINDOW_WIDTH
    page.window.height = WINDOW_HEIGHT
    page.window.resizable = False
    
    app = HyperTimer(page)
    page.add(app)

if __name__ == "__main__":
    ft.app(target=main)
