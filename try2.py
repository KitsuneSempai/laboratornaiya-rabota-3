import flet as ft


class TimeCalculator:
    def __init__(self):
        self.hours1 = ft.TextField(
            label="Часы",
            value="0",
            width=120,
            text_align=ft.TextAlign.CENTER,
            keyboard_type=ft.KeyboardType.NUMBER
        )
        self.minutes1 = ft.TextField(
            label="Минуты",
            value="0",
            width=120,
            text_align=ft.TextAlign.CENTER,
            keyboard_type=ft.KeyboardType.NUMBER
        )
        self.hours2 = ft.TextField(
            label="Часы",
            value="0",
            width=120,
            text_align=ft.TextAlign.CENTER,
            keyboard_type=ft.KeyboardType.NUMBER
        )
        self.minutes2 = ft.TextField(
            label="Минуты",
            value="0",
            width=120,
            text_align=ft.TextAlign.CENTER,
            keyboard_type=ft.KeyboardType.NUMBER
        )

        self.result_text = ft.Text(value="0 ч 0 мин", size=30, weight=ft.FontWeight.BOLD)
        self.add_btn = ft.ElevatedButton(
            "Сложение (+)",
            on_click=self.add_times,
            bgcolor=ft.Colors.GREEN,
            color=ft.Colors.WHITE
        )
        self.subtract_btn = ft.ElevatedButton(
            "Вычитание (-)",
            on_click=self.subtract_times,
            bgcolor=ft.Colors.RED,
            color=ft.Colors.WHITE
        )
        self.reset_btn = ft.TextButton(
            "Очистить все",
            on_click=self.reset_fields
        )
    def get_minutes_from_fields(self, hours_field, minutes_field):
        try:
            hours = int(hours_field.value) if hours_field.value else 0
            minutes = int(minutes_field.value) if minutes_field.value else 0
            return hours * 60 + minutes
        except ValueError:
            return 0
    def format_time(self, total_minutes):
        if total_minutes < 0:
            sign = "-"
            total_minutes = abs(total_minutes)
        else:
            sign = ""
        hours = total_minutes // 60
        minutes = total_minutes % 60
        return f"{sign}{hours} ч {minutes} мин"
    def update_result(self, total_minutes):
        self.result_text.value = self.format_time(total_minutes)
        self.result_text.update()
    def add_times(self):
        minutes1 = self.get_minutes_from_fields(self.hours1, self.minutes1)
        minutes2 = self.get_minutes_from_fields(self.hours2, self.minutes2)
        result_minutes = minutes1 + minutes2
        self.update_result(result_minutes)
    def subtract_times(self):
        minutes1 = self.get_minutes_from_fields(self.hours1, self.minutes1)
        minutes2 = self.get_minutes_from_fields(self.hours2, self.minutes2)
        result_minutes = minutes1 - minutes2
        self.update_result(result_minutes)
    def reset_fields(self):
        self.hours1.value = "0"
        self.minutes1.value = "0"
        self.hours2.value = "0"
        self.minutes2.value = "0"
        self.result_text.value = "0 ч 0 мин"
        self.hours1.update()
        self.minutes1.update()
        self.hours2.update()
        self.minutes2.update()
        self.result_text.update()
    def build(self):
        time_section1 = ft.Container(
            content=ft.Column([
                ft.Text("Первый интервал", size=18, weight=ft.FontWeight.BOLD),
                ft.Row([self.hours1, self.minutes1], alignment=ft.MainAxisAlignment.CENTER),
            ]),
            padding=20,
            bgcolor=ft.Colors.BLUE_50,
            border_radius=10,
        )
        time_section2 = ft.Container(
            content=ft.Column([
                ft.Text("Второй интервал", size=18, weight=ft.FontWeight.BOLD),
                ft.Row([self.hours2, self.minutes2], alignment=ft.MainAxisAlignment.CENTER),
            ]),
            padding=20,
            bgcolor=ft.Colors.GREEN_50,
            border_radius=10,
        )
        return ft.Container(
            content=ft.Column([
                ft.Text(
                    "Калькулятор времени",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.BLUE_700,
                ),
                ft.Divider(height=20),

                ft.Row([
                    time_section1,
                    ft.Container(width=20),  # Отступ
                    time_section2,
                ], alignment=ft.MainAxisAlignment.CENTER),

                ft.Container(height=30),

                ft.Row([
                    self.add_btn,
                    self.subtract_btn,
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=20),

                ft.Container(height=30),

                ft.Container(
                    content=ft.Column([
                        ft.Text("Результат:", size=20, weight=ft.FontWeight.BOLD),
                        self.result_text,
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    padding=20,
                    bgcolor=ft.Colors.GREY_100,
                    border_radius=10,
                    width=400,
                ),

                ft.Container(height=20),
                self.reset_btn,
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=30,
        )
def main(page: ft.Page):
    page.title = "Калькулятор времени"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 700
    page.window_height = 600
    page.window_resizable = False
    calculator = TimeCalculator()
    page.add(calculator.build())
    page.update()
if __name__ == "__main__":
    ft.app(target=main)