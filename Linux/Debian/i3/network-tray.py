"""Small X11 tray launcher for NetworkManager under i3."""
import os
import subprocess as sp
from PyQt6.QtCore import QLockFile, QTimer, QProcess
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMenu, QSystemTrayIcon

def launch(*args):
    QProcess.startDetached(args[0], list(args[1:]))

def connect():
    launch('konsole', '--hide-menubar', '--hide-toolbars', '-e', 'nmtui-connect')

def refresh():
    try:
        result = sp.run(['nmcli', '-t', '-f', 'TYPE,STATE', 'device', 'status'],
                        capture_output=True, text=True, timeout=3, check=True,
                        env=dict(os.environ, LC_ALL='C'))
        states = result.stdout.splitlines()
        if 'wifi:connected' in states:
            icon, label = 'network-wireless-100', 'Wi-Fi connesso'
        elif 'ethernet:connected' in states:
            icon, label = 'network-wired', 'Rete cablata'
        else:
            icon, label = 'network-wireless-0', 'Wi-Fi non connesso'
    except (OSError, sp.SubprocessError):
        icon, label = 'network-wireless-0', 'Rete non disponibile'
    tray.setIcon(QIcon(f'/usr/share/icons/breeze-dark/status/22/{icon}.svg'))
    tray.setToolTip(label + ' — Super + N')

def radio(state):
    launch('nmcli', 'radio', 'wifi', state)
    QTimer.singleShot(1500, refresh)

app = QApplication([])
app.setQuitOnLastWindowClosed(False)
lock = QLockFile(os.path.join(os.environ['XDG_RUNTIME_DIR'], 'i3-network-tray.lock'))
if not lock.tryLock(0):
    raise SystemExit
tray = QSystemTrayIcon()
menu = QMenu()
menu.addAction('Connetti a una rete…', connect)
menu.addAction('Attiva Wi-Fi', lambda: radio('on'))
menu.addAction('Disattiva Wi-Fi', lambda: radio('off'))
menu.addAction('Modifica connessioni…', lambda: launch('kcmshell6', 'kcm_networkmanagement'))
tray.setContextMenu(menu)
tray.activated.connect(lambda reason: connect() if reason == QSystemTrayIcon.ActivationReason.Trigger else None)
timer = QTimer()
timer.timeout.connect(refresh)
timer.start(10000)
refresh()
tray.show()
app.exec()
