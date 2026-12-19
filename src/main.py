#!/usr/bin/env python3
import gi, json, os, sys
gi.require_version('Gtk', '3.0')
try:
    gi.require_version('WebKit2', '4.1')
except ValueError:
    gi.require_version('WebKit2', '4.0')
from gi.repository import Gtk, GLib, Gio, WebKit2
Indicator = None
for ns, mod in (('AyatanaAppIndicator3', 'AyatanaAppIndicator3'), ('AppIndicator3', 'AppIndicator3')):
    try:
        gi.require_version(ns, '0.1')
        Indicator = getattr(__import__("gi.repository", fromlist=[mod]), mod)
        break
    except (ValueError, ImportError, AttributeError):
        continue

BASE = os.path.dirname(os.path.abspath(__file__))
WWW = os.path.join(BASE, 'www')
ICONS = os.path.join(WWW, 'icons')
CFG_DIR = os.path.join(os.path.expanduser('~'), '.config', 'weather-krd')
CFG = os.path.join(CFG_DIR, 'state.json')

def load_state():
    try:
        with open(CFG, encoding='utf-8') as f:
            return f.read()
    except Exception:
        return 'null'

def system_dark():
    try:
        src = Gio.SettingsSchemaSource.get_default()
        if src and src.lookup('org.gnome.desktop.interface', True):
            gs = Gio.Settings.new('org.gnome.desktop.interface')
            keys = gs.list_keys()
            if 'color-scheme' in keys:
                cs = gs.get_string('color-scheme')
                if cs == 'prefer-dark':
                    return True
                if cs == 'prefer-light':
                    return False
            if 'gtk-theme' in keys and 'dark' in gs.get_string('gtk-theme').lower():
                return True
    except Exception:
        pass
    st = Gtk.Settings.get_default()
    try:
        return bool(st.get_property('gtk-application-prefer-dark-theme')) or 'dark' in (st.get_property('gtk-theme-name') or '').lower()
    except Exception:
        return False

class App(Gtk.Application):
    def __init__(self):
        GLib.set_prgname('org.asman.Weather')
        GLib.set_application_name('آسمان')
        super().__init__(application_id='org.asman.Weather', flags=Gio.ApplicationFlags.FLAGS_NONE)
        self.win = None
        self.ind = None
        self.view = None
        self.dark = False

    def do_startup(self):
        Gtk.Application.do_startup(self)
        self.hold()   # keep running (tray) even when the window is hidden
        self.build()

    def do_activate(self):
        # A second launch lands here in the already-running instance: just show the window.
        self.show()

    def build(self):
        self.win = Gtk.Window(title='آسمان')
        try:
            self.win.set_icon_from_file(os.path.join(BASE, 'icon.png'))
        except Exception:
            pass
        self.win.set_default_size(900, 780)
        self.win.connect('delete-event', self.on_close)
        ucm = WebKit2.UserContentManager()
        ucm.register_script_message_handler('bridge')
        ucm.connect('script-message-received::bridge', self.on_msg)
        self.dark = system_dark()
        src = 'window.__STATE__=' + json.dumps(load_state()) + ';window.__DARK__=' + ('true' if self.dark else 'false') + ';'
        ucm.add_script(WebKit2.UserScript.new(src, WebKit2.UserContentInjectedFrames.ALL_FRAMES,
                                              WebKit2.UserScriptInjectionTime.START, None, None))
        self.view = WebKit2.WebView.new_with_user_content_manager(ucm)
        s = self.view.get_settings()
        s.set_property('allow-file-access-from-file-urls', True)
        s.set_property('allow-universal-access-from-file-urls', True)
        self.view.load_uri('file://' + os.path.join(WWW, 'index.html'))
        self.win.add(self.view)
        self.ind = None
        if Indicator:
            self.ind = Indicator.Indicator.new('asman', 'wk-cloudy',
                                               Indicator.IndicatorCategory.APPLICATION_STATUS)
            self.ind.set_icon_theme_path(ICONS)
            self.ind.set_status(Indicator.IndicatorStatus.ACTIVE)
            menu = Gtk.Menu()
            a = Gtk.MenuItem(label='Show'); a.connect('activate', lambda *_: self.show()); menu.append(a)
            q = Gtk.MenuItem(label='Quit'); q.connect('activate', lambda *_: self.quit()); menu.append(q)
            menu.show_all()
            self.ind.set_menu(menu)
            self.ind.set_secondary_activate_target(a)
        self.add_window(self.win)
        self.win.show_all()
        GLib.timeout_add_seconds(3, self.check_theme)

    def check_theme(self):
        d = system_dark()
        if d != self.dark:
            self.dark = d
            self.view.run_javascript('window.setDark&&setDark(%s)' % ('true' if d else 'false'), None, None, None)
        return True

    def show(self):
        self.win.show_all(); self.win.present()

    def on_close(self, *a):
        if self.ind:
            self.win.hide(); return True
        self.quit(); return False

    def on_msg(self, mgr, result):
        try:
            try:
                txt = result.get_js_value().to_string()
            except AttributeError:
                txt = result.get_value().to_string()
            m = json.loads(txt)
        except Exception as e:
            print('bridge error', e); return
        if m.get('type') == 'open':
            u = str(m.get('url', ''))
            if u.startswith('https://') and u.split('/')[2] in ('www.weatherapi.com', 'openweathermap.org', 'open-meteo.com', 'www.linux.krd', 'linux.krd'):
                try:
                    Gio.AppInfo.launch_default_for_uri(u, None)
                except Exception as e:
                    print('open error', e)
        elif m.get('type') == 'close':
            self.on_close()
        elif m.get('type') == 'save':
            os.makedirs(CFG_DIR, exist_ok=True)
            with open(CFG, 'w', encoding='utf-8') as f:
                json.dump(m['state'], f, ensure_ascii=False)
        elif m.get('type') == 'tray' and self.ind:
            self.ind.set_icon_full(m['icon'], m['label'])
            self.ind.set_label(m['label'], 'Amsterdam 00°C')

if __name__ == '__main__':
    sys.exit(App().run(sys.argv))
