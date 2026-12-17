from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput


class HackDemoApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(24),
            spacing=dp(16),
        )

        self.device_label = TextInput(
            hint_text="اسم الجهاز التجريبي (اختياري)",
            multiline=False,
            size_hint_y=None,
            height=dp(48),
        )
        self.demo_message = TextInput(
            hint_text="اكتب رسالة تجريبية",
            multiline=False,
            size_hint_y=None,
            height=dp(48),
        )

        self.output = Label(
            text="تطبيق تجريبي محلي\nلا يتصل بأي جهاز ولا ينفّذ أوامر",
            halign="center",
            valign="middle",
        )
        self.output.bind(
            size=lambda instance, value: setattr(instance, "text_size", value)
        )

        demo_button = Button(
            text="عرض النتيجة التجريبية",
            size_hint_y=None,
            height=dp(52),
        )
        demo_button.bind(on_press=self.show_demo)

        layout.add_widget(self.device_label)
        layout.add_widget(self.demo_message)
        layout.add_widget(self.output)
        layout.add_widget(demo_button)
        return layout

    def show_demo(self, _button):
        device = self.device_label.text.strip() or "جهاز تجريبي"
        message = self.demo_message.text.strip() or "مرحبًا!"
        self.output.text = (
            "محاكاة محلية فقط\n"
            f"{device}: {message}\n"
            "لم يتم الاتصال بأي جهاز."
        )


if __name__ == "__main__":
    HackDemoApp().run()
