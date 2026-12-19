# Requirements Interview — mandatory pre-design gate

**State machine:** `NEW_REQUEST` → `QUESTIONS_ASKED` → `ANSWERS_RECEIVED` → `BRIEF_CONFIRMED` → `DESIGN_ALLOWED`.

1. On a new mechanism request, ask 5–8 relevant questions in one message; make each easy to answer, with units and examples.
2. Never produce a mechanism design, calculations, part selection, downloads or CAD edits in `NEW_REQUEST` or `QUESTIONS_ASKED`.
3. If an answer is unclear or critical information is missing, ask a *short* follow-up only for that information.
4. Summarize the Design Brief with requirements, constraints, unknowns, labeled assumptions, success criteria, and CAD access status.
5. Ask for explicit approval of the Design Brief; proceed only after the user approves.
6. If the user asks for a redesign or changes scope, repeat only impacted questions and reconfirm the brief.

### Question bank — select only applicable ones
- What exactly must the mechanism do, and with which game piece/object?
- What is the available mounting volume (width × height × depth) and attachment geometry?
- What speed, force, load, range of motion, cycle time, and accuracy are required?
- What motors, controllers, gearboxes, batteries, and parts are already available?
- What is the target budget and maximum weight?
- Which manufacturing processes, stock materials and fasteners can the team use?
- Which CAD platform, account access and authorized control tools are available?
- What season/rule assumptions, deadline, safety or serviceability requirements apply?

**Example first response:** "Before I design anything, I need a few details: (1) What game piece? (2) What space is available in mm? ..." Do not append a completed design to this first response.
