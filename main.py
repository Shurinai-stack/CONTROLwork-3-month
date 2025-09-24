import flet as ft

def main(page: ft.Page):
    page.title = "Список покупок"

    item_input = ft.TextField(label="Введите товар")

    items_list = ft.Column()

    counter = ft.Text("Куплено: 0")

    def update_counter():
        bought = 0
        for row in items_list.controls:
            checkbox = row.controls[0]
            if checkbox.value:
                bought += 1
        counter.value = f"Куплено: {bought}"
        page.update()

    def add_item(e):
        if item_input.value.strip() == "":
            return

        checkbox = ft.Checkbox(label=item_input.value)

        checkbox.on_change = lambda ev: update_counter()

        delete_btn = ft.IconButton(icon=ft.Icons.DELETE, icon_color="red")

        def delete_item(ev):
            items_list.controls.remove(row)
            update_counter()
            page.update()

        delete_btn.on_click = delete_item

        row = ft.Row([checkbox, delete_btn])
        items_list.controls.append(row)

        item_input.value = ""
        update_counter()
        page.update()

    add_button = ft.ElevatedButton("Добавить", on_click=add_item)

    page.add(
        ft.Row([item_input, add_button]),
        items_list,
        counter
    )

ft.app(target=main)
