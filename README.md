# SkyHearth — 15.6" Flush Wall-Mount Smart Kitchen Calendar Enclosure

A 3D-printable, zero-visible-wire flush wall-mount enclosure for a DIY 15.6" touchscreen smart kitchen calendar powered by **[OpenSky](https://github.com/CosmoJM/OpenSky)** on an **Orange Pi Zero 3W** and **Acer PM161QT** portable touchscreen monitor.

Designed parametrically in **Autodesk Fusion** (**19 printable parts**, **0 interferences**, **0 non-manifold edges**) and tuned for a **Bambu Lab P1S (`256 × 256 mm`)** in PETG.

![SkyHearth running OpenSky v2.5.1](images/skyhearth_front_screen_on.jpg)

| Flush Wall Mount (Front) | Zero-Wire Side Profile |
| :---: | :---: |
| ![SkyHearth mounted on wall](images/skyhearth_wall_front.jpg) | ![SkyHearth flush side profile](images/skyhearth_wall_side.jpg) |

---

## Key Design Highlights
* **2-Piece Left/Right Split (`197.7 × 245.7 × 43.0 mm` per half):** Fits on a `256 × 256 mm` bed and eliminates both side seams, leaving the entire left USB-C cable pocket unobstructed.
* **Hairline Center Seam:** Steeper `25°` bowtie dovetail keys (`Bowtie_Key_TopCenter` / `BottomCenter`) + `-0.15 mm` draw-tight M3 screw spacing on `Joiner_Top_Center` (`JT`) and `VESA_Center_Spine` lock the front bezel flat and tight.
* **3-Point Monitor Retention & Drop-In Clearance:** `0.9 mm` per-side clearance around the Acer PM161QT, notched bottom locator pads clearing both rubber feet, lower-right Power/OSD slot (`Y = 8..48 mm`), 2 × `Monitor_Top_Clamp` tabs for the thin upper `1/4"` panel, and `VESA_Center_Spine` with `75 mm` M4 standoff pads.
* **Quiet Cross-Flow Active Cooling:** Diagonal airflow from 32 bottom-right intake micro-slots (with slide-in printable 2-part mesh filter cartridge + `Z = 17.3 mm` depth stop) across the Orange Pi heatsink/blower and out a top-left **Noctua NF-A4x10 5V** exhaust bay (`41.2 × 12.8 mm`, `2.5 mm` acoustic standoff, `6 mm` open honeycomb grille). Holds **~55 °C** continuously over multi-day soak tests.
* **Rigid Anti-Lift Orange Pi Zero 3W Cradle:** Ribbed 3-arm cradle (`5.5 mm` T-ribs, `< 0.1 mm` sag), `40 mm` wide-open USB-C window, slim `4.75 mm` cylindrical Wi-Fi antenna clips, flat **T-shaped retention clip** locking into a closed top bridge tunnel (0 extra screws), and **4 built-in cable tie-down slots** (`2` on the Pi cradle + `2` on `VESA_Center_Spine`) framing a `130 × 100 mm` center cable coil bay clear of the wall outlet.
* **Flush Gravity-Locking Wall Mount + Anti-Bump Bottom Catches:**
  * 45° **French Cleat** (`French_Cleat_Frame` + `French_Cleat_Wall`) with fused anti-slide end-stops and **4 rear `1.6 mm` anchor-flange relief pockets** so drywall anchor collars sit flush against the wall.
  * 2 × bottom **`Snap_Peg`** + **`Wall_Snap_Receiver`** spring catches with **`±2.4 mm` vertical adjustment slots** and `1.6 mm` rear anchor recesses so the frame locks dead-flush against drywall without lifting in the cleat.
* **Hidden Standard 1-Gang Wall Outlet:** Accommodates a regular US 1-gang outlet (`69.5 × 117 × 7 mm` cover plate, vertical or horizontal) behind the right half with a `60 × 55 × 19 mm` dual USB-C wall adapter plugged into the top receptacle (`8.15 mm` airgap inside the `34.15 mm` upper cavity).

---

## Repository Contents
* **`exports_P1S/`** — Ready-to-slice, single-filament, manifold-verified `.3mf` files:
  * `exports_P1S/SkyHearth_P1S_All_Parts.3mf` (all 19 core printable bodies)
  * `exports_P1S/Intake_Filter_Cartridge_2Part.3mf` (aligned 2-part intake mesh filter)
  * `exports_P1S/parts/` (all 19 individual `.3mf` parts)
  * `exports_P1S/optional/Fan_Controller_Tray_50x70mm.3mf` *(optional)* — insulated standoff tray for a standard `50 × 70 mm` smart fan-controller perfboard
* **`SkyHearth_Wall_Mounting_Template_1to1.pdf`** — Full-scale 1:1 2-page US Letter drywall template (print at `100%` / Actual Size)
* **`scripts/`** — Utility scripts:
  * `scripts/make_wall_template.py` — Python generator for the 1:1 wall mounting PDF template
  * `scripts/skyhearth-fan.py` & `scripts/install-fan-controller.sh` *(optional)* — GPIO temperature-controlled `0 dBA` Noctua fan daemon for Orange Pi Zero 3W
* **`images/`** — Completed build photos

---

## Hardware Bill of Materials (BOM)
* **Display:** Acer **PM161QT** 15.6" touchscreen portable monitor (`352.4 × 208.0 mm`)
* **SBC:** **Orange Pi Zero 3W** with aluminum heatsink/radial blower (`34 × 65.5 × 16.5 mm`) + external `5 mm` cylindrical Wi-Fi antenna (`69 mm` coax)
* **Exhaust Fan:** **Noctua NF-A4x10 5V** (wired via 2-pin Dupont: **Red → `+5V` Pin 4/2**, **Black → `GND` Pin 6/9/14**, **Yellow tach left unconnected**)
* **Power:** Standard US 1-gang outlet + compact dual USB-C wall adapter (`≤ 60 × 55 × 19 mm`, downward ports) + 90° flat-plane USB-C monitor cables
* **Fasteners:**
  * **20 × M3 brass heat-set inserts** (`Ø4.2 mm` holes: `10` in `Left_Half`, `8` in `Right_Half`, `2` in `OrangePi_Cradle`)
  * **15 × M3 × 8 mm screws** (`4×` JT Seam, `4×` VESA Base, `2×` Top Monitor Clamps *(max 8 mm!)*, `3×` Pi Cradle Arms *(max 8 mm!)*, `2×` Pi Retention Clip)
  * **5 × M3 × 10–12 mm Socket Head Cap Screws (SHCS)** (`3×` French Cleat + `2×` Bottom Snap Pegs)
  * **2 × M4 × 10 mm screws** (monitor 75 mm VESA holes through the `7.1 mm` spine pads)
  * **4 × M3 × 16 mm bolts & nuts** for mounting the Noctua NF-A4x10 *(recommended over Noctua's coarse self-tapping screws, which can strip/split PETG edges)*
  * **Drywall anchors & screws** (`#6`/`#8`, `2–4×` for `French_Cleat_Wall` + `2×` for `Wall_Snap_Receiver_Left/Right`)

---

## Printing Tips (Bambu Lab P1S + PETG)
* **Material:** **PETG** (tested with Polymaker PolyLite PETG at `255 °C` nozzle, `75 °C` Textured PEI plate, `K = 0.035`). Internal brackets can be printed in white/neutral PETG and only the visible outer halves (`Left_Half`, `Right_Half`) in your accent color.
* **Hairline Front Center Seam (`Left_Half` & `Right_Half`, face-down on Textured PEI):**
  * Rotate both halves the **exact same `90°`** on the `256 × 256 mm` bed (nudge ~5 mm back to clear the front purge line & cutter zone) so the matte grain matches across the seam.
  * **Quality → Precision → `Elephant foot compensation`:** **`0.0 mm`**
  * **Quality → `Only one wall on first layer`:** **ON** + **Wall generator:** **`Arachne`**
  * **Speed:** `Initial layer = 50 mm/s`, `Outer wall = 60 mm/s`
  * **Brim:** **`Outer brim only` (`3–4 mm`)**
  * **Supports:** Tree (`Organic`), On build plate only, `50°` threshold angle.
  * Press the assembled bezel **flat face-down on a hard table** while tightening `JT` and `VESA_Center_Spine` screws.
* **Bowtie Dovetail Keys (`T` & `B`):** Scale the flared width axis to **`101.5%`** in the slicer for a zero-wiggle press fit.
* **Printable Intake Mesh Filter (`Intake_Filter_Cartridge_2Part.3mf`):** Set **`Intake_Mesh_Core_0TopBot`** to `0` top layers, `0` bottom layers, `0–1` wall loops, **`38%` Grid or Honeycomb infill** to print an instant dust/insect mesh screen.
* **Heat-Set Inserts in PETG:** Set soldering iron to **`235 °C`** (heat-set tip) / **`245–255 °C`** (conical tip), use gentle vertical pressure, and flatten flush with a cold flat metal edge immediately after withdrawing the iron.

---

## Wall Mounting Instructions
1. Print **`SkyHearth_Wall_Mounting_Template_1to1.pdf`** (2 US Letter Portrait sheets) at **`100%` / Actual Size** (verify the `100 mm` / `4.00"` and `2.00"` scale bars with a ruler).
2. Trim Sheet 2's left edge along the **purple center line**, match all **3 crosshairs**, tape flat, and tape level on the wall using the **`LEVEL LINE (Display Center)`**.
3. Mark the **1-gang vertical outlet box** (right half, safe range `3.5"–5.5"` right of center — plug the dual USB-C adapter into the **TOP** receptacle) and poke **one center pinhole** for the French Cleat (`X = 0`).
4. Remove the paper, center the actual printed **`French_Cleat_Wall`** (`WALL UP` facing you) on that mark with a **bubble level**, mark & install 2–4 wall anchors/stud screws.
5. **Bottom Snap Receivers (Zero-Error Install):** Clip both `Wall_Snap_Receiver` brackets onto the assembled frame's bottom pegs with double-sided tape on their backs, hang the frame on the French Cleat, and press the bottom corners gently to the wall to transfer exact anchor positions. Install the anchors, mount the slotted receivers lightly snug at the bottom of their vertical slots, verify zero upward lift in the cleat when snapped in, then tighten.

---

## Optional Upgrade: `0 dBA` Smart Temperature-Controlled Fan
At constant `5 V` (`4500 RPM`), the Noctua NF-A4x10 keeps the Orange Pi cool (~`55 °C`) but can be faintly audible in a quiet kitchen. With four inexpensive parts on a standard `50 × 70 mm` (`5 × 7 cm`) perfboard, you can run it **completely OFF (`0 dBA`)** during cool idle and whisper-quiet (`~4.15 V`, safely inside Noctua's `4.0–5.5 V` spec) only when warm or during a gentle 90-second hourly air flush:

* **Components:** `1 × 2N3904` NPN transistor (`E–B–C` flat face toward you, legs down), `1 × 1 kΩ` resistor (`R1`), `1 × 1N4001` flyback diode (`D1`), and `1 × 1N4001` series whisper-drop diode (`D2`, optional — drops `5.0 V → ~4.15 V` across the fan).
* **Wiring (Orange Pi Zero 3W v1.2 40-pin header):**
  * **Pin 4 (`+5V`)** → `D2` Anode → `D2` Cathode *(silver stripe)* → **Noctua Red (`+`)** + `D1` Cathode *(silver stripe)*
  * **Noctua Black (`-`)** + `D1` Anode → **`2N3904` Collector** *(right leg)*
  * **`2N3904` Emitter** *(left leg)* → **Pin 6 (`GND`)**
  * **Pin 40 (`PB7` / `gpiochip0` line `39`)** → **`1 kΩ` (`R1`)** → **`2N3904` Base** *(middle leg)*
* **Mounting the Perfboard (`exports_P1S/optional/Fan_Controller_Tray_50x70mm.3mf`):**
  * Prints flat with zero supports (`54.4 × 74.4 × 5.2 mm` slim low-profile). Built-in `1.6 mm` corner standoff ledges keep all solder joints elevated safely off the `1.2 mm` insulating floor, with `28 mm` top/bottom header cutouts and side notches for a single retention zip-tie or rubber band.
  * **Install:** Apply a few drops of **CA glue** along the flat `74.4 mm` right side wall of the tray and bond it directly to the `-X` side of `OrangePi_Cradle` (or stick the flat bottom face to the rear of the monitor with double-sided mounting tape, clear of the right-hand wall outlet).
* **Install the Daemon on the Orange Pi:**
  ```bash
  sudo ./scripts/install-fan-controller.sh
  ```
  Defaults: **ON at `≥ 62 °C`**, **OFF at `≤ 53 °C`**, plus a **90-second gentle flush once per hour** (`journalctl -u skyhearth-fan -n 20` to inspect).

---

## Orange Pi Zero 3W / Armbian Notes for OpenSky
* **Permanent X11 + Touchscreen Launcher (keeps `~/OpenSky` clean for onboard UI updates):**
  Create `~/.local/bin/opensky-start-x11` launching Electron with `--ozone-platform=x11 --disable-gpu --touch-events=enabled --enable-pinch` and override `ExecStart=` via `~/.config/systemd/user/opensky.service.d/x11-orangepi.conf`.
* **Built-in `i2c_dev` on Armbian:** Because Armbian compiles `i2c_dev` into the kernel (`lsmod` does not list it), `install.sh` re-runs `sudo tee /etc/modules-load.d/opensky-i2c.conf` and `sudo modprobe i2c-dev` during automated updates. Adding a minimal `/etc/sudoers.d/opensky-i2c-armbian` rule for those two commands + creating `/etc/NetworkManager/conf.d/90-opensky-wifi.conf` (`wifi.powersave = 2`) lets `opensky update` and touchscreen updates succeed cleanly.

---

## License
* **3D Models (`.3mf`), Wall Template (`.pdf`), Photos & Docs:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (Non-Commercial — free for personal printing & remixing with credit; no commercial resale without permission).
* **Scripts (`scripts/`):** [MIT License](LICENSE).

## Credits & Attribution
* Software powered by **[OpenSky](https://github.com/CosmoJM/OpenSky)** (built on MagicMirror²).
* Hardware enclosure design, parametric Fusion CAD, slicer tuning, and documentation developed collaboratively with **Google Gemini / Antigravity**.
