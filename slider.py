import flet as ft

class Slider(ft.Container):
    def __init__(self, min, max, value, divisions,visible,text):
        super().__init__()
        self.slider_value = ft.Text(value="25%",visible=visible, expand=0, text_align="left")  # Texto para mostrar el valor del slider

        # Slider configurado para porcentajes de 25 a 100
        self.slider = ft.Slider(
            min=min,
            max=max,
            divisions=divisions,  # Divide el rango en pasos de 25% (25, 50, 75, 100)
            value=value,  # Valor inicial
            label="{value}%",  # Muestra el valor como porcentaje
            visible=visible,
            expand=1,
            on_change=self.on_slider_change,  # Evento para manejar cambios
        )

        self.content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(text,visible=visible, expand=0, text_align="left"),
                        self.slider_value,  # Muestra el valor seleccionado
                    ]
                ),
                self.slider,
            ]
        )
    
    def on_slider_change(self, e):
        self.slider_value.value = f"{int(e.control.value)}%"  # Actualiza el texto con el valor del slider
        self.slider_value.update()
