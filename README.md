<p align="center"><img src="docs/hero.png" alt="FRC AI CAD: teach Claude to design FRC mechanisms" width="100%"></p>

<h1 align="center">FRC AI CAD</h1>

<p align="center">
<b>The secret isn't the AI. It's what it knows.</b><br>
A free knowledge pack and design process that teaches Claude to design FRC mechanisms the way a good CAD team does.
</p>

<p align="center">
<img src="https://img.shields.io/badge/license-MIT-D97757" alt="MIT license">
<img src="https://img.shields.io/badge/works%20with-Claude-D97757" alt="Works with Claude">
<img src="https://img.shields.io/badge/CAD-Onshape%20%7C%20SolidWorks-6A9BCC" alt="Onshape or SolidWorks">
<img src="https://img.shields.io/badge/2027%20kickoff-Jan%209-8FBC6F" alt="2027 kickoff January 9">
</p>

---

## What it is

Ask a plain AI chat to "design an intake" and it guesses: invented part numbers, a gear ratio nobody checked, a belt that doesn't exist.

This repository gives Claude what it was missing:

- **Real components:** an index of 151 official product pages from REV Robotics, WestCoast Products, Swerve Drive Specialties and The Thrifty Bot.
- **Engineering rules:** calculations, power-transmission rules (no #25 sprocket on #35 chain), and a validation checklist.
- **A design process with checkpoints:** Claude asks the right questions, writes a design brief, calculates, sources exact parts and only then builds. It stops after every phase and waits for you.

You describe what you want to build. Claude does the legwork, and you stay in control of every decision.

## What's inside

| Folder | What Claude gets from it |
|---|---|
| [`01-SEASON/`](01-SEASON/) | Links to the official FIRST game manuals. 2026 REBUILT is reference only; the 2027 BIOCORE rules are added at kickoff. We link to the manuals and don't re-host them. |
| [`02-CAD-LIBRARY/`](02-CAD-LIBRARY/) | `component-index.csv`, which lists 151 official product pages: motors, controllers, swerve modules, gearboxes, wheels, bearings, shafts, pulleys, belts, sprockets, structure and mechanism kits. |
| [`03-ENGINEERING/`](03-ENGINEERING/) | Calculation reference, power-transmission rules, and the design validation checklist. |
| [`04-WORKFLOW/`](04-WORKFLOW/) | The process: requirements interview, vendor search rules, CAD file acquisition, the CAD automation contract, BOM and evidence, and safety. |
| [`05-PROMPTS/`](05-PROMPTS/) | Ready-to-paste prompts: first run, intake, shooter, elevator, custom mechanism. |
| [`06-EXAMPLES/`](06-EXAMPLES/) | Acceptance test plan: offline smoke test, a real CAD import test, and negative tests. |
| [`CLAUDE.md`](CLAUDE.md) | The instructions Claude follows. This is the brain of the repo. |
| [`tools/`](tools/) | Python calculators (chain, belt, elevator) and a library validator. |
| [`templates/`](templates/) · [`outputs/`](outputs/) | BOM and verification report templates, plus a folder for your results. |

## How to use it

### 1. Get your own copy

Click **Use this template** → **Create a new repository** (best for a team), or **Code** → **Download ZIP**.

### 2. Give it to Claude (pick one)

**A. Claude Code (recommended).** Claude can read every file and run the calculators.

```bash
git clone <your-copy-url>
cd frc-ai-cad
claude
```

Claude Code loads `CLAUDE.md` automatically.

**B. Claude desktop app.** Start a chat, add the `frc-ai-cad` folder so Claude can read it, then say:

> Read CLAUDE.md and START-HERE.md and follow them.

**C. A Claude Project (claude.ai).** Create a Project and paste the contents of `CLAUDE.md` into the project instructions. Upload the `.md` and `.csv` files as project knowledge. The Python tools only run where Claude can execute code; otherwise Claude shows the math in chat.

### 3. Connect your CAD (optional)

This repo does **not** control your computer by itself. Without a CAD connection, Claude still delivers a full build plan with parts, dimensions, mates and a BOM, and clearly says `CAD NOT CREATED`.

To let Claude work inside Onshape or SolidWorks, connect a tool you authorize yourself, for example computer use in the Claude desktop app, or a browser extension for Onshape in the browser. Read [`04-WORKFLOW/CAD-Automation-Contract.md`](04-WORKFLOW/CAD-Automation-Contract.md) first.

> Never paste passwords, API keys or Onshape session cookies into a chat or commit them to this repo.

### 4. Ask

Paste [`05-PROMPTS/First-Run.md`](05-PROMPTS/First-Run.md) and fill in the brackets, or just ask:

> Design a Kraken-powered over-the-bumper intake with 2 in rollers for our swerve chassis. We use Onshape.

If you prefer clicking, open [`interactive-setup.html`](interactive-setup.html) in your browser. It builds the prompt for you to copy. It doesn't connect to Claude or grant any access.

## What happens next

| Phase | Claude does | You do |
|---|---|---|
| **0. Access** | Asks how much it may touch: **A** CAD/desktop control, **B** browser/CAD tab only, **C** planning only | Pick one |
| **1. Questions** | Asks 4–7 multiple-choice questions about game piece, space, speed, motors you own, tools, budget | Answer like `1B, 2D, 3A` |
| **2. Design brief** | Writes requirements, assumptions and measurable acceptance criteria | Approve or correct it |
| **3. Engineering** | Does the calculations and proposes two concepts with a recommendation | Continue / Revise / Stop |
| **4. Sourcing** | Finds exact SKUs from official vendors and checks for CAD | Approve downloads |
| **5. CAD** | Builds or imports with your authorized tool, then checks mates, motion and interference | Approve edits |
| **6. Delivery** | Hands over the BOM, a verification report and open issues | Go build it |

Every result is labeled `VERIFIED`, `ESTIMATED`, `NOT_CHECKED` or `BLOCKED`. Nothing is downloaded, imported or edited without your OK.

## Tools

Python 3.9+ with no extra packages. Run from the repo root:

```bash
# HTD 5 mm, 18T -> 36T at 156.85 mm centers: about 450 mm, which is a 90T belt
python3 tools/mechanism_calcs.py belt --pitch-d1-mm 28.65 --pitch-d2-mm 57.30 --center-mm 156.85

# #25 chain, 12T -> 36T at 180 mm centers
python3 tools/mechanism_calcs.py chain --teeth1 12 --teeth2 36 --pitch-mm 6.35 --center-mm 180

# 6 kg carriage, 3 m/s² up, 19 mm drum radius
python3 tools/mechanism_calcs.py elevator --mass-kg 6 --accel-m-s2 3 --drum-radius-mm 19 --efficiency 0.8

# Check the library and run the tests
python3 tools/validate_library.py
python3 -m unittest discover -s tests -v
```

## 2027 season

The **2027 BIOCORE** game is revealed at kickoff on **January 9, 2027**. Until then, Claude treats every 2027 rule as `NOT_CHECKED`.

After kickoff, add the official 2027 manual links to [`01-SEASON/README.md`](01-SEASON/README.md). Link to the manual instead of uploading the PDF, because FIRST asks that its materials not be re-hosted.

## Honest limits

- **No CAD files are bundled.** The library points to official product pages. Claude finds and checks the CAD at the vendor, and you respect each vendor's license.
- **No computer control is included.** CAD automation comes from a tool you connect and authorize.
- **The calculators give first-order estimates.** Prototype, measure and test before you trust a number.
- This is an unofficial community project. It is not affiliated with or endorsed by FIRST or any manufacturer listed. Trademarks belong to their owners.

## Contributing

Pull requests are welcome for verified part links and SKUs, engineering corrections, CAD integration adapters and real CAD test reports. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Credits

Made by Deniz, an FRC mentor ([@denizmakesit](https://www.instagram.com/denizmakesit/) on Instagram). It's released under the [MIT License](LICENSE), so use it, fork it, and send it to your CAD team.
