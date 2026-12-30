import json, re, subprocess
from pathlib import Path

labels = {int(n): label for n, label in re.findall(r'^set \$ws([1-7]) "([^"]+)"', Path(__file__).with_name('config').read_text(), re.M)}

def buttons(rows):
    for output in dict.fromkeys(w['output'] for w in rows):
        present = {w['num'] for w in rows if w['output'] == output}
        for n, label in labels.items():
            if n not in present:
                yield dict(name=label, num=n, output=output, focused=False, visible=False, urgent=False)
    for row in rows:
        if row.get("id") and row["num"] in labels and row["name"] == str(row["num"]):
            row = dict(row, name=labels[row["num"]])
        yield row

def update():
    rows = json.loads(subprocess.check_output(['i3-msg','-t','get_workspaces']))
    print(json.dumps(sorted(buttons(rows), key=lambda w:w['num'])), flush=True)

if __name__ == '__main__':
    with subprocess.Popen(['i3-msg','-t','subscribe','-m','["workspace","output"]'], stdout=subprocess.PIPE) as events:
        update()
        for event in events.stdout:
            update()
