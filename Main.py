import flet as ft
import maininterface

def main(page: ft.Page):
    page.title = "Cotizador"
    page.window_width = 360
    page.window_height = 720
    page.window_resizable = False
    page.add(
        ft.ResponsiveRow(
            controls=[
                maininterface.main_Interface()
            ],
            vertical_alignment="start",  # Alineación vertical
        )
    )

ft.app(target=main)