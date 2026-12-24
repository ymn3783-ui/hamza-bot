from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class HamzaBotLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=24, spacing=16, **kwargs)
        self.status = Label(text="بوت الحمزة جاهز", font_size="24sp")
        btn = Button(text="اختبار التشغيل", size_hint_y=None, height=120)
        btn.bind(on_press=self.on_test)
        self.add_widget(self.status)
        self.add_widget(btn)

    def on_test(self, _instance):
        self.status.text = "يعمل بنجاح على أندرويد"


class HamzaBotApp(App):
    def build(self):
        return HamzaBotLayout()


if __name__ == "__main__":
    HamzaBotApp().run()
