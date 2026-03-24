#Esun programa que integrará un título, un subtitulo, una caja de texto
#para pedir un nombre, un botón, que al dar click sobre el va a mostrar
#el mensaje: "Hola [nombre]"

import flet as ft
#from views.mostrar_productos import productos_view
from views.mostrar_datos import products_view

def main(page: ft.Page):
    page.title = "Aplicación con estilos"
    page.scroll=ft.ScrollMode.ADAPTIVE
    page.add(products_view(page))

if __name__ == "__main__":
    ft.run(main)
