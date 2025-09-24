import flet as ft

def main(page: ft.Page):
    page.title = "✅ Lista de Tarefas"
    page.window_width = 400
    page.window_height = 500
    page.vertical_alignment = ft.MainAxisAlignment.START

    tarefas = ft.Column()  # container para as tarefas

    # Campo de texto onde o usuário digita a tarefa
    entrada_tarefa = ft.TextField(label="Digite uma tarefa", width=300)

    # Função chamada ao clicar no botão
    def adicionar_tarefa(e):
        if entrada_tarefa.value.strip():  # evita tarefas vazias
            tarefas.controls.append(ft.Text(f"• {entrada_tarefa.value}"))
            entrada_tarefa.value = ""  # limpa o campo
            page.update()  # atualiza a interface

    # Botão para adicionar tarefa
    botao_adicionar = ft.ElevatedButton(text="Adicionar", on_click=adicionar_tarefa)

    # Adicionando componentes à página
    page.add(
        ft.Text("Lista de Tarefas", size=20, weight=ft.FontWeight.BOLD),
        entrada_tarefa,
        botao_adicionar,
        tarefas
    )

# Executa o app Flet
ft.app(target=main)
