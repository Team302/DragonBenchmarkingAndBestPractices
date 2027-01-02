# End Effector Types

## Roller / Compliant-Wheel End Effector

Spinning compliant rollers pull game pieces into the mechanism and eject them. Rollers may use compliant wheels, surgical tubing, foam, or similar materials.

### Pros

- Tolerates moderate intake misalignment.
- Works well for balls, rings, cubes, and other compliant objects.
- Can provide both intake and controlled release.
- Provides continuous game-piece control while spinning.

### Cons

- Roller wear, compression, and surface condition affect performance.
- Excessive roller force can damage or deform game pieces.
- Debris can reduce traction or become wrapped around shafts.
- Requires a powered or actively controlled roller surface.

## Pneumatic Claw or Pincher Gripper

Piston-driven jaws or fingers open and close to grasp game pieces.

### Pros

- Fast and relatively lightweight when pneumatic infrastructure is already available.
- Provides strong binary open and closed states.
- Simple to control with solenoid valves.

### Cons

- Usually binary unless additional valving or mechanisms provide intermediate positions.
- Requires compressor, storage, tubing, valves, and pressure management.
- Piston force and finger geometry must be tuned for the game piece.
- Jaws may lose grip if actuators or check valves are not controlled carefully.

## Electric or Servo Gripper

Brushless motors, servo motors, or other electric actuators drive jaws or rollers.

### Pros

- Provides variable speed or position control.
- Avoids compressor and pneumatic pressure management.
- Can use encoder feedback for controlled opening, closing, and gripping force.
- Suitable for rollers or mechanically articulated jaws.

### Cons

- Motor and gearbox selection affects weight, heat, and control complexity.
- Position control requires adequate sensing and software tuning.
- Stall conditions and current limits must be considered.
- Roller or jaw traction still depends on materials and geometry.

## Suction or Vacuum Head

Cups or foam seals attach to flat, non-porous surfaces using a vacuum pump or venturi generator.

### Pros

- Grips flat surfaces without mechanically wrapping around the game piece.
- Can manipulate objects quickly and without finger clearance around the full perimeter.
- Works well on smooth, low-leakage surfaces.

### Cons

- Performance decreases on dust, textured surfaces, holes, or porous materials.
- Requires a pump, venturi system, tubing, valves, and leakage control.
- Vacuum loss can cause unexpected release.
- Multiple cups may be needed to maintain alignment and grip stability.

## Hook, Spear, or Latching End Effector

Passive or actuated geometry is used for hanging, grabbing field elements, or dragging rigid objects.

### Pros

- Provides reliable attachment for specific rigid shapes.
- May operate passively or with a simple actuator.
- Can fit in locations where a full claw cannot.
- Useful for climbing, latching, and carrying long or irregular objects.

### Cons

- Attachment geometry is often highly game-specific.
- Hooks may release unexpectedly if alignment is poor.
- Passive latch mechanisms require careful engagement and disengagement behavior.
- Spears or rigid points may concentrate impact loads and create damage risks.

## Sensor-Assisted End Effector

Claws or rollers include beam-break sensors, distance sensors, proximity sensors, or cameras to verify possession and alignment.

### Pros

- Confirms when a game piece is acquired.
- Helps prevent dropped or misaligned objects.
- Supports automated intake, indexing, and scoring sequences.
- Provides repeatable feedback for software state machines.

### Cons

- Sensors may require calibration and shielding from ambient light or debris.
- A false positive or false negative can disrupt autonomous or teleoperated sequences.
- Added wiring and programming increase system complexity.
- Sensor placement must remain reliable when the mechanism moves or flexes.
