import flet as ft

class MaterialesMenu(ft.Menu):
    def __init__(self):
        super().__init__("Materiales")
        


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

