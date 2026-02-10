import flet as ft


def app(page: ft.Page):
    plain_text = ft.Text(value="Hello world!")
    history = []

    def clear_history(e):
        history.clear()
        history_text.value = ""

    delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    history_text = ft.Text()


    def change(e):
        txt = user_input.value.strip()
        user_input.value = ""
        history.append(txt)
        print(history)
        history_text.value = "История имён: \n" + ", \n".join(history)
        
        if txt:
            plain_text.color = None
            plain_text.value = f" Hello {txt}"
        else:
            plain_text.value = "Введите правильное имя!"
            plain_text.color = ft.Colors.RED

    def remove_last(e):
        if history:
            history.pop()
            history_text.value = "История имён: \n" + ", \n".join(history)
        else:
            history_text.value = "История пуста!"

    remove_button = ft.IconButton(icon=ft.Icons.REMOVE, on_click=remove_last)

    btn = ft.TextButton("Отправить", on_click=change)

    

    user_input = ft.TextField(label="Enter name", on_submit=change)                                                       

    page.add(plain_text,user_input,btn, history_text,remove_button, delete_button)


ft.app(app)