# Da EndeavourOS a Debian

Vedi anche le [scorciatoie di i3](../i3-shortcuts.md). Esegui i comandi da questa cartella con il tuo utente.

## i3

Installa i3, i3status, Konsole, Rofi, feh, Python 3 e il font Hack. Controlla che il comando `librewolf` funzioni. Se usi Flatpak, sostituiscilo nel file i3/config con `flatpak run io.gitlab.librewolf-community`.

Verifica la configurazione con la versione di i3 del PC Debian prima di copiarla. Se non riconosce `workspace_command`, commenta quella riga e riprova. La barra mostrerà solo gli spazi attivi.

```sh
i3 -C -c "$PWD/i3/config" && (
  set -e
  mkdir -p ~/.config
  if [ -e ~/.config/i3 ]; then
    cp -a ~/.config/i3 ~/.config/i3.backup-"$(date +%Y%m%d-%H%M%S)"
  fi
  mkdir -p ~/.config/i3
  cp -R i3/. ~/.config/i3/
)
```

Entra in i3 e prova Super + Invio, Super + D e Super + B. Per aprire anche i link con LibreWolf selezionalo come predefinito nelle impostazioni del browser.

Per le altre scorciatoie controlla Dolphin, Spectacle, btop, nmtui-connect, pactl, i3lock, xss-lock, dex e i moduli KDE per schermo e Bluetooth. Lo script opzionale network-tray.py richiede PyQt6 e NetworkManager.

## Konsole e Codex

Installa Zsh prima di usare il profilo Konsole. I comandi seguenti conservano i file già presenti. Se esistono, confrontali e integra solo le preferenze che ti servono.

```sh
mkdir -p ~/.local/share/konsole ~/.config ~/.codex
cp -n konsole/zsh.profile ~/.local/share/konsole/
cp -n konsole/konsolerc ~/.config/
cp -n codex/config.toml ~/.codex/
```

La copia di Codex contiene solo il flag di rilevamento del lettore di schermo. Installa Codex separatamente, accedi sul nuovo PC e autorizza i progetti locali singolarmente. Non sincronizzare l'intera cartella ~/.codex nel vault pubblico.

## Soglie di carica opzionali

Solo per computer con BAT0, entrambe le soglie charge_control_start_threshold e charge_control_end_threshold scrivibili, systemd e sudo. Evita gestori concorrenti delle soglie. Dal percorso di questa guida esegui:

```sh
mkdir -p ~/.local/bin
install -m 755 bin/batteria-casa bin/batteria-viaggio ~/.local/bin/
~/.local/bin/batteria-casa
```

Super + X apre il menu. Casa imposta 75/80, Viaggio ripristina 0/100. Conferma con sudo nel terminale. La scelta viene salvata in /etc/tmpfiles.d/80-batteria-bat0.conf. Per disattivarla esegui batteria-viaggio e poi rimuovi quel file con sudo.

## Blocco e avvisi

Per il blocco dopo 10 minuti e alla sospensione servono xset (x11-xserver-utils), xss-lock e i3lock. Entra di nuovo nella sessione i3 per avviare i programmi. Lo script battery-alert.py usa Python 3 e i3-nagbar per segnalare il 20% e il 10% durante la scarica. Verifica che la batteria si chiami BAT0 in /sys/class/power_supply e adatta il percorso se necessario.
