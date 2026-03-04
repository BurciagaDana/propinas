import flet as ft

def app_principal(page: ft.Page):
    page.title = "Calculadora de Propina"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    input_monto = ft.TextField(
        label="Monto de la cuenta ($)",
        width=250,
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    texto_porcentaje = ft.Text("Porcentaje: 10%")
    resultado_propina = ft.Text("Propina: $0.00", size=16)
    resultado_total = ft.Text("Total final: $0.00", size=18, weight="bold")

    def actualizar_calculo(e=None):
        try:
            monto = float(input_monto.value)
            porcentaje = control_slider.value

            valor_propina = monto * porcentaje / 100
            total_pagar = monto + valor_propina

            resultado_propina.value = f"Propina: ${valor_propina:.2f}"
            resultado_total.value = f"Total final: ${total_pagar:.2f}"

        except ValueError:
            resultado_propina.value = "Propina: $0.00"
            resultado_total.value = "Total final: $0.00"

        page.update()

    def al_mover_slider(e):
        texto_porcentaje.value = f"Porcentaje: {int(control_slider.value)}%"
        actualizar_calculo()

    control_slider = ft.Slider(
        min=0,
        max=20,
        divisions=20,
        value=10,
        on_change=al_mover_slider
    )

    input_monto.on_change = actualizar_calculo

    page.add(
        ft.Column(
            [
                ft.Text("Calculadora de Propina 💰", size=26, weight="bold"),
                input_monto,
                texto_porcentaje,
                control_slider,
                resultado_propina,
                resultado_total,
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

ft.app(target=app_principal)
