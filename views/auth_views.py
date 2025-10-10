from enum import auto
import re
import flet as ft
from database import DstabaseManager

def LoginView(page: ft.Page, db: DstabaseManager):
    username_field = ft.TextField(label="Имя пользователя", width=300, autofocus=True)
    password_field = ft.TextField(label="Пароль", password=True, can_reveal_password=True, width=300)
    error_text = ft.Text(color=ft.Colors.RED, visible=False)

    def login_click(e):
        if username_field.value == "" or password_field.value == "":
            error_text.value = "Заполните все поля!"
            error_text.visible = True
            page.update()
        else:
            user = db.get_user(username_field.value)
            if user and db.check_password(password_field.value, user['password_hash']):
                page.session.set("user_id", user['id'])
                page.session.set("username", user['username'])
                page.go("/")
            else:
                error_text.value = "Неверный логин или пароль!"
                error_text.visible = True
                page.update()
    
    return ft.View(
        "/login",
        [
            ft.AppBar(
                title=ft.Text("Вход", size=35, weight=ft.FontWeight.BOLD),
                bgcolor=ft.Colors.BLUE_GREY_900,
            ),
            ft.Column(
                [
                    username_field,
                    password_field,
                    error_text,
                    ft.ElevatedButton("Войти", on_click=login_click, bgcolor=ft.Colors.YELLOW),
                    ft.TextButton("Зарегистрироваться", on_click=lambda e: page.go("/register"))
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment = ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


def RegisterView(page: ft.Page, db: DstabaseManager):
    username_field = ft.TextField(label="Имя пользователя", width=300, autofocus=True)
    password_field = ft.TextField(label="Пароль", password=True, can_reveal_password=True, width=300)
    error_text = ft.Text(color=ft.Colors.RED, visible=False)

    def register_click(e):
        if not username_field.value or not password_field.value:
            error_text.value = 'Имя пользователя и пароль не могут быть пустыми.'
            error_text.visible = True
            page.update()
            return
        user_id = db.add_user(username_field.value, password_field.value)
        if user_id:
            db.add_default_categories(user_id)
            page.go("/login")
        else:
            error_text.value = 'Пользователь с таким именем уже существует.'
            error_text.visible = True
            page.update()
    
    return ft.View(
        "/register",
        [
            ft.AppBar(
                title=ft.Text("Регистрация", size=35, weight=ft.FontWeight.BOLD),
                bgcolor=ft.Colors.BLUE_GREY_900,
            ),
            ft.Column(
                [
                    username_field,
                    password_field,
                    error_text,
                    ft.ElevatedButton("Зарегистрироваться", on_click=register_click, bgcolor=ft.Colors.YELLOW),
                    ft.TextButton("Войти", on_click=lambda e: page.go("/login"))
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment = ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        ],
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )