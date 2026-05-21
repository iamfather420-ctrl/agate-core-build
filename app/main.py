# ==============================================================================
# CLAIM OF INTELLECTUAL PROPERTY & ORIGINAL PROVENANCE
# AUTHOR / TRUSTEE: TODD JEFFREY ITES JR. (TJ)
# PROJECT ANCHOR: SOLVEX DECENTRALIZED PIPELINE CAAS
# ==============================================================================

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.utils import get_color_from_hex
from kivy.core.window import Window

class SolveXNodeApp(App):
    def build(self):
        # Basic layout 
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Set background clear color
        Window.clearcolor = get_color_from_hex('#121212')
        
        # Header Label
        self.lbl_header = Label(
            text='SolveX Node UI\n[color=00FF00]Status: Active[/color]',
            font_size='24sp',
            markup=True,
            halign='center',
            size_hint=(1, 0.4)
        )
        
        # Status Label
        self.lbl_status = Label(
            text='Initializing Consensus Ledger...',
            font_size='16sp',
            color=get_color_from_hex('#00FF00'),
            halign='center',
            size_hint=(1, 0.4)
        )
        
        # Action Button
        self.btn_sync = Button(
            text='Enforce 380-Byte Protocol',
            size_hint=(1, 0.2),
            background_color=get_color_from_hex('#2980b9'),
            color=(1,1,1,1),
            font_size='18sp'
        )
        self.btn_sync.bind(on_press=self.on_sync_pressed)
        
        layout.add_widget(self.lbl_header)
        layout.add_widget(self.lbl_status)
        layout.add_widget(self.btn_sync)
        
        return layout

    def on_sync_pressed(self, instance):
        self.lbl_status.text = "Forensic Audit Executed.\nConsensus Ledger in Sync."

if __name__ == '__main__':
    SolveXNodeApp().run()
