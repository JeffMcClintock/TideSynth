#!/usr/bin/env python3
"""E19's win/GMPI cell: TIDE-Rack.gmpi hosted by SynthEdit, which IS a GMPI host.

The venue question first, because five windows cells recorded "win/GMPI has no
venue" and that was wrong: SynthEdit's own headless CLI (SynthEditCL) scans
`.gmpi` files, registers `TIDE Synth: TIDE Rack` from the factory folder, and
instantiates it with a `<Controller/>`. No new host had to be written.

WHAT THIS MEASURES, and the answer is a FAIL with a mechanism:

  the controller builds and pushes the rack document -- `TIDE: document loaded,
  pushing N byte document (generation 1)` -- and the processor never receives
  it. `rackPrepared` stays false, so TIDE writes `unprepared - writing silence`
  and a 60-second render is DIGITAL SILENCE. With nothing running there is
  nothing for the animation, pixel-diff or int/enum clauses to measure.

  The document travels on PARAMETER 4 (`dsp`), written by the controller with
  `host->setParameter` (SynthEditController.cpp:398) and carried to the
  processor's blob pin BY THE WRAPPER in every other format. The GMPI format
  has no wrapper -- SynthEdit is the host -- and that carriage is what is
  missing. See BACKLOG E96.

THREE CONTROLS, because "it was silent" is worth nothing on its own:

  * AUDIO CHAIN (arm 4). A factory oscillator through the same `--render-audio`
    verb reads peak -6.0 dBFS. So silence is a fact about TIDE's rack, not
    about the render path.
  * BLOB CARRIAGE (arm 5). The controller's OTHER blob write -- parameter 1,
    the saved chunk -- lands in the host's patch memory and persists: the saved
    project carries ~26,000 base64 characters under `shortName="chunk"`. So a
    controller CAN write a blob parameter in this host; what fails is
    specifically host->processor delivery of the one that has a DSP pin.
  * RESOURCES (arm 7). Remove TIDE's resources from the staged folder and the
    trace names the folder it looked in, which is the staged folder itself. So
    the resource folder resolves correctly here, and arm 3's failure is not a
    missing DefaultRack.

THE PROVENANCE TRAP, which cost this run forty minutes and is the reason arm 2
asserts a file path rather than an id. SynthEdit scans the SYSTEM third-party
folder (`ModulePath`, here `C:\\Program Files\\Common Files\\SynthEdit\\modules`)
BEFORE the factory folder, first registration of an id wins, and
`-factorysemsfolder` deliberately skips only the USER-domain scan
(EditorLib/Application.cpp:640-680). On a box with TIDE installed, a staged
build therefore never loads: the developer's installed `TIDE-Rack.gmpi`
answers, silently. Measured against it, this probe "found" that TIDE cannot
resolve its bundle resources under a GMPI host -- a phantom, created entirely
by the installed copy living in a folder with no resources beside it. The fix
is arm 2's: stage a copy whose registration id is byte-patched to
`TIDE Synth: PROBERack` (same length, so the binary needs no relink), then
assert against the plugin cache that the file which registered is the staged
one. This is the `fx_ident` lesson from the VST3 cell in a venue where no host
API can be asked.

EXIT CODE. 0 means every arm read what is recorded above -- including the
documented failure. If arm 3 ever sees `building rack`, this exits 1 and says
so: that is SynthEdit's host having gained the carriage, and the cell should be
re-measured rather than trusted from this file.

    python3 tests/e19_win_gmpi_probe.py \
        --gmpi build-e19gmpi/SynthEditSem/Release/TIDE-Rack.gmpi \
        --cl   C:/SE/SE16/build/SynthEditCL/Release/SynthEditCL.exe \
        --factory C:/SE/SE16/SynthEdit2/PlugIns
"""
from __future__ import annotations

import argparse
import array
import math
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

PROBE_ID = "TIDE Synth: PROBERack"
SHIPPED_ID = "TIDE Synth: TIDE Rack"
# TIDE's own resources, staged beside the .gmpi by TIDE_Rack_stage_resources.
RESOURCES = [
    "ControlsXp.xml", "Converters.xml", "DefaultRack.synthedit", "EnvelopeAdsr.xml",
    "MidiPlayer2.xml", "Oscillator.xml", "Oscillator-waveforms.svg", "PatchMemory.xml",
    "VaFilters.xml",
]
CACHE_DIR = Path(r"C:\ProgramData\SynthEdit")

results: list[tuple[bool, str, str]] = []


def arm(ok: bool, name: str, detail: str) -> None:
    results.append((ok, name, detail))
    print(f"  {'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)


def run_cl(cl: Path, factory: Path, lines: list[str], work: Path, tag: str,
           rescan: bool = False) -> tuple[int, str, str]:
    script = work / f"{tag}.script"
    script.write_text("\n".join(lines) + "\n", encoding="utf-8")
    cmd = [str(cl), "-factorysemsfolder", str(factory)]
    if rescan:
        cmd.append("-rescan")
    cmd += ["--script", str(script)]
    p = subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=900)
    (work / f"{tag}.jsonl").write_text(p.stdout, encoding="utf-8")
    (work / f"{tag}.err").write_text(p.stderr, encoding="utf-8")
    return p.returncode, p.stdout, p.stderr


def wav_peak_dbfs(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        sw, n = w.getsampwidth(), w.getnframes()
        a = array.array({2: "h", 4: "i"}[sw])
        a.frombytes(w.readframes(n))
    if not len(a):
        return -math.inf
    peak = max(abs(x) for x in a) / float(2 ** (8 * sw - 1))
    return 20 * math.log10(peak) if peak > 0 else -math.inf


def newest_override_cache() -> Path | None:
    caches = sorted(CACHE_DIR.glob("Plugin-Cache-16-CL-override-*.xml"),
                    key=lambda p: p.stat().st_mtime, reverse=True)
    return caches[0] if caches else None


def stage_venue(gmpi: Path, factory: Path, work: Path) -> Path:
    """A factory folder of our own: the real factory modules, TIDE's resources,
    and an id-patched copy of the staged .gmpi. Nothing installed is touched."""
    plugins = work / "plugins"
    if plugins.exists():
        shutil.rmtree(plugins)
    shutil.copytree(factory, plugins)
    staged = gmpi.parent
    for name in RESOURCES:
        src = staged / name
        if src.exists():
            shutil.copy2(src, plugins / name)
    if (staged / "Prefabs").is_dir():
        shutil.copytree(staged / "Prefabs", plugins / "Prefabs", dirs_exist_ok=True)

    data = gmpi.read_bytes()
    old, new = f'id="{SHIPPED_ID}"'.encode(), f'id="{PROBE_ID}"'.encode()
    assert len(old) == len(new), "the probe id must be the same length as the shipped one"
    if data.count(old) != 1:
        raise SystemExit(f"expected one {old!r} in {gmpi}, found {data.count(old)}")
    (plugins / "TIDE-Rack-probe.gmpi").write_bytes(data.replace(old, new))
    return plugins


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gmpi", required=True, type=Path,
                    help="the staged TIDE-Rack.gmpi (built with -DRACK_ADAPTOR_TRACE=1)")
    ap.add_argument("--cl", required=True, type=Path, help="SynthEditCL.exe")
    ap.add_argument("--factory", required=True, type=Path,
                    help="a factory PlugIns folder to copy (SE16/SynthEdit2/PlugIns)")
    ap.add_argument("--work", type=Path, default=Path("build-e19gmpi-probe"))
    ap.add_argument("--duration", type=float, default=60.0,
                    help="render length in AUDIO seconds; the row's window is 60")
    args = ap.parse_args()

    if os.name != "nt":
        print("this probe is Windows-only: the venue is SynthEditCL's .gmpi scan")
        return 0

    work = args.work.resolve()
    (work / "out").mkdir(parents=True, exist_ok=True)
    out = work / "out"

    print("E19 win/GMPI -- TIDE-Rack.gmpi in SynthEdit's own GMPI host\n")

    # ---- arm 1: the staged binary exists
    arm(args.gmpi.is_file(), "arm 1 staged .gmpi",
        f"{args.gmpi} ({args.gmpi.stat().st_size if args.gmpi.is_file() else 0} bytes)")
    if not args.gmpi.is_file():
        return 2

    plugins = stage_venue(args.gmpi, args.factory, work)

    # ---- arm 2: the host registers the module, and it is OUR file
    rc, so, se = run_cl(args.cl, plugins,
                        ["--new", f'--list-modules {out / "modules.xml"}'],
                        work, "a2", rescan=True)
    mods = (out / "modules.xml").read_text(encoding="utf-8", errors="replace")
    arm(f'id="{PROBE_ID}"' in mods, "arm 2a probe id registered", PROBE_ID)

    cache = newest_override_cache()
    registered = ""
    if cache:
        m = re.search(r'<Plugin id="' + re.escape(PROBE_ID) + r'"[^>]*file="([^"]*)"',
                      cache.read_text(encoding="utf-8", errors="replace"))
        registered = m.group(1) if m else ""
    ours = registered.lower().startswith(str(plugins).lower())
    arm(ours, "arm 2b the staged file answered", registered or "no cache entry")

    # the shadowing control: say which file owns the SHIPPED id on this box
    shipped_file = ""
    if cache:
        m = re.search(r'<Plugin id="' + re.escape(SHIPPED_ID) + r'"[^>]*file="([^"]*)"',
                      cache.read_text(encoding="utf-8", errors="replace"))
        shipped_file = m.group(1) if m else ""
    print(f"      (the shipped id on this box resolves to: {shipped_file or 'nothing installed'})")

    # ---- arm 3: instantiate, render the row's own 60-second window
    wav = out / "tide.wav"
    rc, so, se = run_cl(args.cl, plugins, [
        "--new",
        f'--add-module "{PROBE_ID}" 100,100 --as tide',
        f'--save-as {out / "proj.synthedit"}',
        f'--render-audio {wav} --duration {args.duration:g} --from $tide:Left --from-r $tide:Right',
    ], work, "a3")
    trace = [l for l in se.splitlines() if l.startswith("TIDE:")]
    (out / "a3.trace").write_text("\n".join(trace), encoding="utf-8")

    def traced(pat: str) -> bool:
        return any(re.search(pat, l) for l in trace)

    arm(traced(r"controller #\d+ initialized"), "arm 3a controller initialised",
        "SynthEdit creates the GMPI <Controller/>")
    arm(traced(r"default rack loaded, \d+ byte document"), "arm 3b default rack loaded",
        next((l for l in trace if "default rack loaded" in l), "")[6:])
    arm(traced(r"document .*pushing \d+ byte document"), "arm 3c controller pushed the document",
        next((l for l in trace if "pushing" in l), "")[6:])
    built = traced(r"building rack from \d+ byte document")
    arm(not built, "arm 3d processor never built the rack",
        "no 'building rack' line -- the push does not arrive"
        if not built else "IT BUILT: SynthEdit's host now carries parameter 4, re-measure the cell")
    arm(traced(r"unprepared - writing silence"), "arm 3e processor reports unprepared",
        "writing silence to the host's output buffers")
    peak = wav_peak_dbfs(wav) if wav.is_file() else 0.0
    arm(peak == -math.inf, "arm 3f the render is digital silence",
        f"{args.duration:g}s, peak {peak:.1f} dBFS")

    # ---- arm 4: positive control for the render path
    ctrl = out / "control.wav"
    run_cl(args.cl, plugins, [
        "--new",
        '--add-module "SE Oscillator (naive)" 100,100 --as osc',
        f'--render-audio {ctrl} --duration 2 --from $osc:"Audio Out"',
    ], work, "a4")
    cpeak = wav_peak_dbfs(ctrl) if ctrl.is_file() else -math.inf
    arm(cpeak > -12.0, "arm 4 CONTROL a factory oscillator is audible",
        f"peak {cpeak:.1f} dBFS through the same verb")

    # ---- arm 5: control -- a controller CAN write a blob parameter here
    proj = (out / "proj.synthedit").read_text(encoding="utf-8", errors="replace")
    m = re.search(r'<param[^>]*shortName="chunk"[^>]*>(.*?)</param>', proj, re.S)
    chunk_len = len(m.group(1)) if m else 0
    dsp_empty = bool(re.search(r'<param[^>]*shortName="dsp"[^>]*/>', proj))
    arm(chunk_len > 1000 and dsp_empty, "arm 5 CONTROL controller blob reaches patch memory",
        f'chunk param carries {chunk_len} chars; dsp param saves nothing (by design)')

    # ---- arm 6: a live engine and a live panel session change nothing
    rc, so, se = run_cl(args.cl, plugins, [
        f'--load {out / "proj.synthedit"}',
        f'--screenshot {out / "panel1.png"} --view panel',
        "--start-audio --null-driver",
        "--ping settle", "--ping settle2",
        f'--screenshot {out / "panel2.png"} --view panel',
        "--stop-audio",
    ], work, "a6")
    same = ((out / "panel1.png").read_bytes() == (out / "panel2.png").read_bytes()
            if (out / "panel1.png").is_file() and (out / "panel2.png").is_file() else False)
    still_unprepared = any("unprepared - writing silence" in l for l in se.splitlines())
    arm(same and still_unprepared, "arm 6 live engine + live panel session",
        "two panel renders byte-identical, still unprepared")

    # ---- arm 7: control -- the resource folder DOES resolve to the staged folder
    hidden = work / "resources-aside"
    hidden.mkdir(exist_ok=True)
    moved = []
    for name in RESOURCES + ["Prefabs"]:
        src = plugins / name
        if src.exists():
            shutil.move(str(src), str(hidden / name))
            moved.append(name)
    rc, so, se = run_cl(args.cl, plugins, [
        "--new", f'--add-module "{PROBE_ID}" 100,100 --as tide',
    ], work, "a7")
    m = re.search(r"no DefaultRack\.synthedit in bundle resources \(([^)]*)\)", se)
    named = m.group(1) if m else ""
    arm(bool(named) and Path(named.rstrip("\\/")).resolve() == plugins.resolve(),
        "arm 7 CONTROL the resource folder is the module's own directory",
        named or "the diagnostic named no folder")
    for name in moved:
        shutil.move(str(hidden / name), str(plugins / name))

    failed = [n for ok, n, _ in results if not ok]
    print(f"\n{len(results) - len(failed)} of {len(results)} arms as recorded")
    if failed:
        print("NOT as recorded: " + ", ".join(failed))
        print("\nIf arm 3d is among them, SynthEdit's GMPI host has gained the"
              " parameter-4 carriage E96 asks for. Re-measure the cell.")
        return 1
    print("\nVERDICT: the win/GMPI venue is reachable and E19's win/GMPI cell FAILS."
          "\nThe rack never reaches the DSP, so there is nothing to animate. BACKLOG E96.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
