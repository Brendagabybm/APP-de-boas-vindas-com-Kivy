from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class BoasVindasApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        self.titulo = Label(
            text="App de Boas-Vindas",
            font_size=32,
            size_hint=(1, 0.2),
            bold=True
        )
        self.layout.add_widget(self.titulo)

        self.nome_input = TextInput(
            hint_text="Digite seu nome",
            multiline=False,
            size_hint=(1, 0.2),
            font_size=20
        )
        self.layout.add_widget(self.nome_input)

        self.botao_enviar = Button(
            text="Enviar",
            size_hint=(1, 0.2),
            font_size=24,
            background_color=(0.2, 0.6, 1, 1), 
            color=(1, 1, 1, 1)  
        )
        self.botao_enviar.bind(on_press=self.enviar_nome)
        self.layout.add_widget(self.botao_enviar)

        self.mensagem = Label(
            text="",
            font_size=22,
            size_hint=(1, 0.4),
            halign="center",
            valign="middle"
        )
        self.mensagem.bind(size=self.atualizar_alinhamento)
        self.layout.add_widget(self.mensagem)

        return self.layout

    def atualizar_alinhamento(self, *args):
        self.mensagem.text_size = self.mensagem.size

    def enviar_nome(self, instance):
        nome = self.nome_input.text.strip()
        if nome:
            self.mensagem.text = f"Bem-vindo(a), {nome}!"
        else:
            self.mensagem.text = "Por favor, digite seu nome."


if __name__ == "__main__":
    BoasVindasApp().run()