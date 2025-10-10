import flet as ft
from views.auth_views import LoginView
from views.auth_views import RegisterView
from views.main_views import FinanceTRackerApp
from database import DstabaseManager
def main(page: ft.Page):
    page.title = "Финансовый трекер"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.window_width = 1200
    page.window_height = 800
    page.update()

    db = DstabaseManager(
        host = "localhost",
        user = "root",
        password = "123456",
        database = "flet_projects"
    )

    def route_change(route):
        page.views.clear()
        user_id = page.session.get("user_id")

        if page.route == '/login':
            page.views.append(LoginView(page, db))
        elif page.route == '/register':
            page.views.append(RegisterView(page, db))
        else:
            if not user_id:
                page.go("/login")
            else:
                user = {"id": user_id, "username": page.session.get("username")}
                app = FinanceTRackerApp(page, user, db)
                page.views.append(app.build())
        page.update()

    page.on_route_change = route_change
    page.go(page.route)

ft.app(main)