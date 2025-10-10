from calendar import leapdays
import re
import flet as ft
import itertools
import os
import shutil
import uuid
from datetime import datetime
from database import DstabaseManager
from views.ui_factory import UIFactory
class FinanceTRackerApp:
    def __init__(self, page:ft.Page, user: dict, db: DstabaseManager):
        self.page = page
        self.user = user
        self.user_id = user["id"]
        self.db = db
        self.db.add_default_categories(self.user_id)
        self.operations = []
        self.goals = []
        self.categories = []
        self.current_filter = 'all'
        self.sidebar_size = 220
        self.min_sidebar_size = 190
        self.max_sidebar_size = 420
        self.assets_dir = "assets"
        self.selected_receipt_path = None
        self.file_picker_context = 'add'
        self._init_controls()

    def toogle_theme(self, e):
        if self.page.theme_mode == 'dark':
            self.page.theme_mode = 'light'
            self.controls['theme_button'].icon = ft.Icons.DARK_MODE
            self.controls['content_area'].bgcolor = '#F5F5F5'
            self.controls['header'].bgcolor = '#F5F5F5'
        else:
            self.page.theme_mode = 'dark'
            self.controls['theme_button'].icon = ft.Icons.LIGHT_MODE
            self.controls['content_area'].bgcolor = '#1e1e1e'
            self.controls['header'].bgcolor = '#1e1e1e'
        self.page.update()
    
    def _get_controls(self, name):
        return self.controls[name]
    
    def get_content(self, tab_index):
        return self.tab_contents.get(tab_index, ft.Text('Неизвестная вкладка'))
    
    def set_content(self, index, e):
        self._get_controls('content_area').content = self.get_content(index)
        self.page.update()

    def divider_update(self, e: ft.DragUpdateEvent):
        new_width = self.sidebar_size + e.delta_x
        if self.min_sidebar_size <= new_width <= self.max_sidebar_size:
            self._get_controls('sidebar_container').width = new_width
            self.sidebar_size = new_width
            self._get_controls('sidebar_container').update()


    def _init_controls(self):
        ui_factory = UIFactory(self)
        self.controls = ui_factory.create_all_controls()
        self.tab_contents = ui_factory.create_tab_content(self.controls)

    

    def build(self):
        def logout(e):
            self.page.session.clear()
            self.page.go('/login')
        username_text = ft.Text(f'Пользователь:{self.user['username']}', weight=ft.FontWeight.BOLD)
        sidebar_content = ft.Column([

            ft.ListTile(
            leading=ft.Icon(ft.Icons.ATTACH_MONEY),
            title=ft.Text("Учет доходов и расходов"), on_click=lambda e: self.set_content(0, e)
            ),
            ft.ListTile(
            leading=ft.Icon(ft.Icons.PIE_CHART_OUTLINE),
            title=ft.Text("Категории"), on_click=lambda e: self.set_content(1, e)
            ),
            ft.ListTile(
            leading=ft.Icon(ft.Icons.INSERT_CHART),
            title=ft.Text("Аналитиика доходов и расходов"), on_click=lambda e: self.set_content(2, e)
            ),
            ft.ListTile(
            leading=ft.Icon(ft.Icons.SAVINGS),
            title=ft.Text("Цели и накопления")
            ),
            ft.ListTile(
            leading=ft.Icon(ft.Icons.LOGOUT),
            title=ft.Text("Выйти"), on_click=logout
            ),
            ])
        
        sidebar_container = ft.Container(
            content=ft.Column([
                ft.Row([username_text], alignment=ft.MainAxisAlignment.CENTER), ft.Divider(),
                sidebar_content
            ]),
            width=self.sidebar_size, bgcolor=ft.Colors.BLUE_200, padding=10
        )
        self.controls['sidebar_container'] = sidebar_container

        sidebar_wrapper = ft.Container( 
            content=ft.Column([sidebar_container], alignment=ft.MainAxisAlignment.CENTER), expand=False
        )

        divider = ft.GestureDetector(mouse_cursor=ft.MouseCursor.RESIZE_LEFT_RIGHT,
                                     drag_interval=10, 
                                     content=ft.VerticalDivider(width=3, color=ft.Colors.GREY_300),
                                     on_horizontal_drag_update=self.divider_update
        )

        layout = ft.Row([
            sidebar_wrapper,
            divider,
            ft.Column([
                self._get_controls('header'), self._get_controls('content_area')
            ], expand=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
        ], expand=True)

        return ft.View(
            '/',
            [layout],
            padding=0
        )
