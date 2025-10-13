import flet as ft

class main_Interface(ft.Container):
    def __init__(self):
        super().__init__()
        
        #BOTONES
        self.material_B = ft.TextButton(text="Lista Materiales", expand=1,
                                        style=ft.ButtonStyle(
                                        color=ft.colors.WHITE,
                                        bgcolor=ft.colors.BLUE_400,
                                        padding=ft.padding.all(20),
                                    )
        )
        self.lista_productos_B=ft.TextButton(text="Lista Productos", expand=1,
                                             style=ft.ButtonStyle(
                                            color=ft.colors.BLUE_400,
                                            bgcolor=ft.colors.WHITE,
                                            padding=ft.padding.all(20),
                                        )
        )
        self.calc_Precio_B=ft.TextButton(text="Calcular Precio",
                                         expand=1,
                                         style=ft.ButtonStyle(
                                             color=ft.colors.WHITE,
                                             bgcolor=ft.colors.GREEN_400,
                                             padding=ft.padding.all(20),
                                         )
        )
        

        #TEXTFIELDS
        self.cant_Horas_TF = ft.TextField(label="Horas", value="", expand=1)
        self.precio_Horas_TF= ft.TextField(label="$/hr", value="", expand=1)
        self.costo_total_Material= ft.TextField(label="Costo Total Material", value="", disabled=True, expand=1)
        self.costo_total_Mano= ft.TextField(label="Costo Total Mano de Obra", value="", disabled=True, expand=1)
        self.precio_Total= ft.TextField(label="Precio Total", value="", disabled=True, expand=1)
        self.precio_Total_IVA= ft.TextField(label="Precio Total IVA", value="", disabled=True, expand=1)

        #DROPDOWN
        self.options_Patron = [
            ft.dropdown.Option("Si"),
            ft.dropdown.Option("No"),
        ]

        
        #SLIDERS
        self.ganancia_Patron_sd= Slider(25,100, 25, 3, visible=True,text="Costo %:")
        self.ganancia_total_sd= Slider(25,200, 25, 7, visible=True, text="Ganancia %:")


        self.content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        self.lista_productos_B,
                        self.material_B,
                    ]
                ),
                ft.Container(
                    content=None
                ), 
                ft.Column(
                    controls=[
                        ft.Text("Horas Cotizadas",
                                expand=1),
                        ft.Row(
                            controls=[
                                self.cant_Horas_TF,
                                self.precio_Horas_TF,
                            ]
                        ),
                        ft.Row(
                            controls=[
                                ft.Dropdown(
                                    label="¿Patron Comprado?",
                                    options=self.options_Patron,
                                    expand=1,
                                ),
                                ft.TextField(
                                    label="Precio Patron",
                                    value="",
                                    visible=True,
                                    expand=1,
                                ),
                            ]
                        ),
                    ] 
                ),
                self.ganancia_Patron_sd,  # Slider para seleccionar porcentaje
                self.ganancia_total_sd,
                self.calc_Precio_B,
                ft.Column(
                    controls=[
                        ft.Row(
                            controls=[
                                self.costo_total_Material,
                                self.costo_total_Mano,
                            ]
                        ),
                        ft.Row(
                            controls=[
                                self.precio_Total,
                                ft.Checkbox(label="IVA - 16%", value="", expand=1),
                            ]
                        ),
                        self.precio_Total_IVA,
                    ]
                ),
            ], alignment="start"
        )

    # Método para manejar cambios en el slider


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



class material_Row(ft.Container):
    def __init__(self, material_name, material_price_total):
        super().__init__()

        # Asignar los controles al atributo self.content para que se rendericen
        self.content = ft.Row(
            controls=[
                ft.TextField(label="Material Name", value=material_name, disabled=True,expand=1),
                ft.TextField(label="Gramos", value="", expand=1),
                ft.TextField(label="TotalCost", value=material_price_total, disabled=True, expand=1)
            ],
            alignment="start"
        )

