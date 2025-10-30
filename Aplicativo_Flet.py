# Projeto 14 — Aplicativo com Flet (Lista de Tarefas)
# Para rodar: instale o Flet → pip install flet

import flet as ft

def main(page: ft.Page):
    page.title = "✅ Lista de Tarefas"
    page.theme_mode = "light"
    page.window_width = 400
    page.window_height = 600

    # Lista onde as tarefas serão armazenadas
    tarefas = ft.Column()

    # Função para adicionar tarefas
    def adicionar_tarefa(e):
        if campo_tarefa.value.strip() == "":
            page.snack_bar = ft.SnackBar(ft.Text("⚠️ Digite uma tarefa!"))
            page.snack_bar.open = True
            page.update()
            return
        nova_tarefa = ft.Checkbox(label=campo_tarefa.value)
        tarefas.controls.append(nova_tarefa)
        campo_tarefa.value = ""
        page.update()

    # Função para remover tarefas marcadas
    def remover_tarefas(e):
        tarefas.controls = [t for t in tarefas.controls if not t.value]
        page.update()

    # Campo de entrada e botões
    campo_tarefa = ft.TextField(label="Digite uma nova tarefa", width=300)
    botao_add = ft.ElevatedButton("Adicionar", icon=ft.icons.ADD, on_click=adicionar_tarefa)
    botao_remover = ft.ElevatedButton("Remover concluídas", icon=ft.icons.DELETE, on_click=remover_tarefas)

    # Layout principal
    page.add(
        ft.Column(
            [
                ft.Text("📝 Lista de Tarefas", size=25, weight="bold"),
                ft.Row([campo_tarefa, botao_add], alignment="center"),
                tarefas,
                ft.Divider(),
                botao_remover
            ],
            spacing=15,
            horizontal_alignment="center"
        )
    )

# Executar o app
ft.app(target=main)
