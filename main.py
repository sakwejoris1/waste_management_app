from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.utils import platform

from screens.dashboard import DashboardScreen
from screens.education import EducationScreen
from screens.incentive import IncentiveScreen
from screens.map import MapScreen
from screens.report import ReportScreen


# Desktop-only window sizing
if platform not in ("android", "ios"):
    Window.size = (360, 640)


class WasteManagementApp(App):

    def build(self):
        self.load_kv_files()

        sm = ScreenManager()
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(EducationScreen(name='education'))
        sm.add_widget(IncentiveScreen(name='incentive'))
        sm.add_widget(MapScreen(name='map'))
        sm.add_widget(ReportScreen(name='report'))

        sm.current = 'dashboard'
        return sm

    def load_kv_files(self):
        Builder.load_file('kv/dashboard.kv')
        Builder.load_file('kv/education.kv')
        Builder.load_file('kv/incentive.kv')
        Builder.load_file('kv/map.kv')
        Builder.load_file('kv/report.kv')

    def on_start(self):
        print("Waste Management App Started")

    def on_pause(self):
        return True

    def on_resume(self):
        pass

    def on_stop(self):
        pass


class CameraScreen(Screen):
    pass


class SplashScreen(Screen):
    pass


if __name__ == '__main__':
    WasteManagementApp().run()
