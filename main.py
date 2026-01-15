from kivy.app import App
from kivy.uix.label import Label

class GreenSuccessApp(App):
    def build(self):
        # Yeh label confirm karega ki compilation sahi hua hai
        return Label(text='Build 101: Finally Green!')

if __name__ == '__main__':
    GreenSuccessApp().run()
