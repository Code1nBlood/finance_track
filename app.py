import flet as ft
def main(page: ft.Page):
    page.title = "Финансовый трекер"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.window_width = 1200
    page.window_height = 800
    page.update()

    def button_clicked(e):
        counter.value = str(int(counter.value) + 1)
        page.update()

    counter = ft.Text("0", text_align=ft.TextAlign.CENTER, style=ft.TextThemeStyle.DISPLAY_LARGE)
    page.add(
        ft.ElevatedButton("Counter", on_click=button_clicked),
        counter,
    )
ft.app(main)