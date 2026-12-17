     from kivy.app import App
     from kivy.uix.boxlayout import BoxLayout
     from kivy.uix.button import Button
     from kivy.uix.label import Label
     from kivy.uix.textinput import TextInput
     from kivy.uix.image import Image

     class AndroidSpyApp(App):
         def build(self):
             layout = BoxLayout(orientation='vertical')

             self.device_id = TextInput(hint_text='Enter Device ID')
             layout.add_widget(self.device_id)

             self.command = TextInput(hint_text='Enter Command')
             layout.add_widget(self.command)

             self.output = Label(text='Output will appear here')
             layout.add_widget(self.output)

             self.screen = Image(source='screen.png')
             layout.add_widget(self.screen)

             send_button = Button(text='Send Command')
             send_button.bind(on_press=self.send_command)
             layout.add_widget(send_button)

             return layout

         def send_command(self, instance):
             device_id = self.device_id.text
             command = self.command.text
             # هنا يمكنك إضافة الكود لارسال الأمر إلى الجهاز المستهدف
             self.output.text = f'Sent command: {command} to device: {device_id}'

     if __name__ == '__main__':
         AndroidSpyApp().run()
     