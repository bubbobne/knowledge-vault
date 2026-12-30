import json
import subprocess as sp
import sys
import time
from workspaces import labels

def query(kind):
    return json.loads(sp.check_output(['i3-msg', '-t', kind]))

def command(cmd):
    sp.run(['i3-msg', '-q', cmd], check=True)

def windows(node):
    if node.get('window'):
        yield node
    for child in node['nodes'] + node['floating_nodes']:
        yield from windows(child)

def terminal():
    if 'quickterm' in query('get_marks'):
        command('[con_mark="^quickterm$"] scratchpad show')
        return
    process = sp.Popen(['konsole', '--separate', '--hide-menubar', '--hide-toolbars'])
    for _ in range(60):
        time.sleep(.1)
        if process.poll() is not None:
            return
        for w in windows(query('get_tree')):
            if w.get('window_properties', {}).get('class','').lower() != 'konsole':
                continue
            prop = sp.run(['xprop','-id',str(w['window']),'_NET_WM_PID'], capture_output=True,text=True)
            if prop.stdout.strip().endswith('= '+str(process.pid)):
                command(f'[con_id={w["id"]}] mark --add quickterm, floating enable, resize set 82 ppt 62 ppt, move position center, move scratchpad')
                command('[con_mark="^quickterm$"] scratchpad show')
                return

def navigate(step):
    current = next(w['num'] for w in query('get_workspaces') if w['focused'])
    target = (current-1+step)%7+1 if current in labels else (1 if step>0 else 7)
    command('workspace "' + labels[target] + '"')

if __name__ == '__main__':
    if sys.argv[1] == 'term':
        terminal()
    else:
        navigate(int(sys.argv[1]))
