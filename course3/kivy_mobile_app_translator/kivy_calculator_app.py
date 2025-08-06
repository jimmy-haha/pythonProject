from kivy.app import App
from kivy.properties import ObjectProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class CalculatorApp(App):
    
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.input_box_1 = TextInput(multiline=False, size_hint=(1, 0.4), hint_text='Enter a number')
        self.input_box_2 = TextInput(multiline=False, size_hint=(1, 0.4), hint_text='Enter a number')
        self.add_button = Button(text="Add", size_hint=(1, 0.2))

        self.add_button.bind(on_press=self.add)
        self.result = Label(text='', size_hint=(1, 0.4))

        self.layout.add_widget(self.input_box_1)
        self.layout.add_widget(self.input_box_2)
        self.layout.add_widget(self.add_button)
        self.layout.add_widget(self.result)
        
        return self.layout
    
    def add(self, instance):
        try:
            self.result.text = f"Result: {str(float(self.input_box_1.text) + float(self.input_box_2.text))}"
        except ValueError:
            self.result.text = "Please enter valid numbers."


CalculatorApp().run()