"""
САЙТ СРАЗУ В ОКНЕ - НЕТ ЧЕРНОГО ФОНА
"""
import os

os.environ['KIVY_NO_CONSOLELOG'] = '1'

from kivy.app import App
from kivy.core.window import Window
import threading
import time


class InstantWebsiteApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Сразу запускаем поток с WebView
        threading.Thread(target=self.android_webview_thread, daemon=True).start()

    def build(self):
        # Сразу делаем окно НЕВИДИМЫМ
        Window.clearcolor = (0, 0, 0, 0)  # Полностью прозрачное
        Window.size = (0, 0)  # Нулевой размер

        # Ничего не показываем в Kivy
        from kivy.uix.widget import Widget
        w = Widget()
        w.size = (0, 0)
        return w

    def android_webview_thread(self):
        """Поток для создания WebView"""
        # Ждем чтобы Kivy успел инициализироваться
        time.sleep(0.1)

        try:
            import android
            from jnius import autoclass

            print("Создаем WebView...")

            # Получаем Activity
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            activity = PythonActivity.mActivity

            # Создаем WebView
            WebView = autoclass('android.webkit.WebView')
            webview = WebView(activity)

            # Настраиваем
            WebSettings = autoclass('android.webkit.WebSettings')
            settings = webview.getSettings()
            settings.setJavaScriptEnabled(True)
            settings.setDomStorageEnabled(True)

            # Загружаем сайт
            webview.loadUrl("https://kildear-2ib6.onrender.com")

            # КЛЮЧЕВОЕ: заменяем ВСЁ содержимое окна на WebView
            activity.setContentView(webview)

            print("✓ Сайт в окне!")

        except Exception as e:
            print(f"Ошибка: {e}")


# Запуск
InstantWebsiteApp().run()