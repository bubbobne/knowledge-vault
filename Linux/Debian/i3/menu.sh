#!/bin/sh
choose() {
    rofi -theme Arc-Dark -dmenu -i -no-custom -p "$1"
}
case "$1" in
power)
    action=$(printf '%s\n' 'Blocca' 'Sospendi' 'Riavvia' 'Spegni' 'Batteria casa 75–80%' 'Batteria viaggio 100%' | choose Sessione) || exit 0
    case "$action" in
        'Batteria casa '*) mode=casa ;;
        'Batteria viaggio '*) mode=viaggio ;;
        *) mode= ;;
    esac
    if [ -n "$mode" ]; then
        exec konsole --separate --hold -e "$HOME/.local/bin/batteria-$mode"
    fi
    if [ "$action" != Blocca ]; then
        [ "$(printf 'Annulla\nConferma\n' | choose "$action?")" = Conferma ] || exit 0
    fi
    case "$action" in
        Blocca) exec i3lock -c 15181e ;;
        Sospendi) i3lock -c 15181e && systemctl suspend ;;
        Riavvia) systemctl reboot ;;
        Spegni) systemctl poweroff ;;
    esac ;;
help)
    choose 'Scorciatoie i3' >/dev/null <<'HELP'
Super + 1…7                 Vai allo spazio
Super + Shift + 1…7         Sposta finestra nello spazio
Super + Ctrl + ← / →        Spazio precedente / successivo
Super + Tab                 Torna all’ultimo spazio
Alt + Tab                   Cerca una finestra
Super + frecce              Seleziona finestra
Super + Shift + frecce      Sposta finestra
Super + D                   Cerca applicazioni
Super + Shift + D           Dolphin
Super + B                   LibreWolf
Super + N                   Connessioni Wi-Fi e rete
Super + P                   Monitor e proiettori
Super + Shift + B           Bluetooth
Super + Invio               Konsole
Super + Ctrl + Invio        Terminale HPC
Super + T                   Mostra / nascondi terminale
Super + M                   Monitor risorse btop
Super + F                   Schermo intero
Super + W / E               Schede / affiancamento
Super + H / V               Prossima divisione orizzontale / verticale
Super + R                   Ridimensiona con le frecce, Esc per uscire
Super + Shift + Spazio      Finestra mobile / affiancata
Super + Shift + Q           Chiudi finestra
Stamp                       Copia area negli appunti
Super + Esc                 Blocca
Super + X                   Menu sessione e batteria
Super + Shift + C           Ricarica configurazione
Super + F2                  Questo elenco
HELP
    ;;
esac
