import subprocess
from pathlib import Path

def test_already_loaded_map():
    code = """
const fs = require('fs'), vm = require('vm');
let markers = 0;
class Map { loaded(){return true} on(){} once(){} }
class Marker { setLngLat(){return this} setPopup(){return this} addTo(){markers++;return this} }
class Popup { setHTML(){return this} }
const args = {maplibregl:{Map,Marker,Popup}, document:{getElementById:()=>({})},
  console, fetch:async url=>({json:async()=>({areas:[{}],hotspots:[],points:[]})})};
vm.runInNewContext(fs.readFileSync('src/web/main.js','utf8'),args);
setImmediate(()=>{process.exitCode = markers === 1 ? 0 : 42});
"""
    result = subprocess.run(["node", "-e", code], cwd=Path(__file__).resolve().parents[1])
    assert result.returncode == 0, "daily-regression" if result.returncode == 42 else "node failure"
