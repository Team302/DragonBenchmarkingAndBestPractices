# Elevator Types

FRC robot elevators are mainly categorized by stage count (single- vs. multi-stage) and rigging architecture—most notably cascade and continuous—along with the drive/power-transmission medium (chain, belt, cord/Dyneema, or powered return-to-home).



By Stage Count

• Single-stage: One moving carriage on uprights; simple and rigid, but reach stays within the robot's initial fixed height.
• Multi-stage (2+ nested stages): Telescoping rails that multiply vertical reach beyond starting height, trading off extra weight, bearing complexity, and rigging tension.


By Drive & Transmission Media

• Chain & sprocket: Durable and straightforward for single-stage or COTS kits (e.g., #25/#35 chain with tensioners), with heavier rotating mass than cord.
• Timing belt (in-tube or external): Quiet, low-backlash linear motion; often paired with constant-force springs or counterbalances.
• Cord / Dyneema (UHMWPE) & drums: Very light and compact for multi-stage reach, though cable stretch requires tensioning hardware and periodic adjustment.
• COTS elevator kits vs. custom:

| Type | Description | Pros | Cons |
|---|---|---|---|
| Cascading | Stages move together at the same distance/speed relative to their parent stage. Popular because COTS parts and cable routing are widely available, though adding >3 stages gets tight/width-constrained and mid-extension center of mass rises quickly. |  |  |
| Continuous | Rigging routes so inner stages move first and the carriage stays near the top of the stack relative to stage travel. Often easier to scale to more stages and lower required reduction, with more custom routing and potentially indeterminate mid-travel positions. |  |  |
| Powered return-to-home / differential variants |  Designs that actively pull stages both up and down (rather than relying purely on gravity to retract), such as clamped-cable return setups discussed by multiple users on Chief Delphi, or specialized belt-differential lifts that combine lift and arm motion. |  |  |
| Rotating |  |  |  |
