"""Exercise each example using the public SDK command, without editing the checkout."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

cases = {
    'desktop/maze': ('', 'Shortest route: 21 steps'),
    'desktop/parts': ('', '$49.30'),
    'desktop/resistor': ('220\n', '220 ohms: red red brown gold'),
    'pico2/thermometer': ('', '23 C\n-5.0625 C\nsensor unavailable\n12.5 C\n27 C'),
}
tool = Path(sys.argv[1]).resolve()/'cvmlab'
for folder, (data, expected) in cases.items():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)/'project copy'
        shutil.copytree(Path(__file__).parent/folder, root)
        project = root/'project.json'
        settings = json.loads(project.read_text())
        for mode in ('Debug', 'Release'):
            settings['build_type'] = mode
            project.write_text(json.dumps(settings))
            result = subprocess.run([sys.executable, tool, 'run', project], input=data,
                                    text=True, stdout=subprocess.PIPE, timeout=30, check=True)
            if expected not in result.stdout:
                raise SystemExit(f'{folder} {mode} produced {result.stdout!r}')
            print(folder, mode, 'OK')
