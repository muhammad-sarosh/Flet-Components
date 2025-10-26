import flet as ft

# 'constants' is a SimpleNamespace with a 'colors' SimpleNamespace inside it

class ConfirmButton(ft.ElevatedButton):
    def __init__(self, text, callback, constants, width=95, expand=False):
        super().__init__()
        self.text = text
        self.color = "white"
        self.width = width
        self.expand = expand
        self.bgcolor = {
            ft.ControlState.DEFAULT: constants.colors.primary_2,
            ft.ControlState.HOVERED: constants.colors.primary_2
        }
        self.style = ft.ButtonStyle(
            alignment=ft.alignment.center,
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=ft.Padding(6, 14, 6, 16)
        )
        self.on_click = callback

class CancelButton(ft.OutlinedButton):
    def __init__(self, text, callback, constants, width=95, expand=False):
        super().__init__()
        self.content = ft.Text(text, color=constants.colors.primary)
        self.width = width
        self.expand = expand
        self.style = ft.ButtonStyle(
            alignment=ft.alignment.center,
            shape=ft.RoundedRectangleBorder(radius=12),
            padding=ft.Padding(6, 14, 6, 16),
            side=ft.BorderSide(width=1.5, color=constants.colors.primary)
        )
        self.on_click = callback