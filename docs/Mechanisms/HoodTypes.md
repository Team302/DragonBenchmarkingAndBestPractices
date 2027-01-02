# Hood Types

## Fixed Hood

A fixed hood is locked at one release angle. Shot distance is normally changed with flywheel RPM, robot position, or turret rotation.

### Pros

- Lowest mechanical complexity.
- Fewer moving parts and fewer potential failure points.
- Easier to manufacture and maintain.

### Cons

- Shot arcs may become awkward at extreme ranges.
- Limited ability to adjust trajectory independently of wheel speed or position.

## Passive Deflector

A passive deflector is a static curved guide that redirects game pieces toward the goal.

### Pros

- Mechanically simple.
- May use launch wheels below the deflector instead of a top-and-bottom flywheel.
- No active hood positioning system is required.

### Cons

- Adjustment requires manual mechanical changes or other control methods.
- The shot trajectory may be sensitive to game-piece state and launch speed.

## Rack-and-Pinion or Gear-Driven Hood

A motor drives a gear rack or internal pinions to provide continuous hood-angle control.

### Pros

- Continuous adjustment.
- High stiffness.
- Repeatable positioning with encoder feedback.

### Cons

- Requires accurate rack and gear alignment.
- Added gearbox, motor, and bearing components increase complexity.

## Sector Gear or Linkage Hood

A motor drives a sector gear or linkage system to sweep the hood through its range.

### Pros

- Can provide favorable mechanical advantage.
- Suitable for large hood travel or high load.

### Cons

- Linkage and sector gears require packaging space.
- Geometry must be designed carefully to avoid binding or overtravel.

## Linear Servo or Actuator Hood

A compact linear servo or actuator directly changes the hood angle.

### Pros

- Quick adjustment.
- Compact packaging.
- No heavy gearbox is required in many designs.

### Cons

- Actuator stroke and force limits can restrict hood travel.
- Side loading must be controlled.
- Encoder or end-stop feedback may be necessary.

## Pneumatic or Multi-Position Hood

Pneumatic cylinders, solenoids, or mechanical catches move the hood between discrete preset angles.

### Pros

- Fast changes between known positions.
- Simple preset-angle control.
- Mechanical stops provide repeatable positioning.

### Cons

- Limited to a discrete number of positions.
- Requires pneumatic routing and control hardware.
- Stopping loads and hard-position indexing need careful design.

## Roll-Top Desk Hood

A roll-top desk hood is an adjustable curved hood that bends along a track like a tambour door. It changes launch angle without requiring a large rigid arc.

### Pros

- Flexible shell can be 3D printed or made from thin polycarbonate or composite slats.
- Guided pins or rollers define the curved path.
- Rack-and-pinion, belt, or leadscrew actuation can provide repeatable angle control.
- Integrated rollers can maintain ball contact and compression across angles.
- Saves vertical envelope space and keeps a low profile.
- Provides a continuous guiding surface across the adjustment range.

### Cons

- Groove friction and debris can cause binding.
- Flexure fatigue can occur under high ball throughput.
- Curved-slot tolerances are unforgiving.

### Common Construction

- Use pins or rollers in curved side-plate grooves.
- Pair actuation with an encoder or limit switch for indexing.
- Consider carrying idle or driven guide wheels with the hood.

## Hooded-Roller or Active-Surface Hood

Idle or driven rollers and grippier liners are integrated along the hood arc.

### Pros

- Reduces friction.
- Helps preserve ball speed.
- Can tune spin or compression.
- Provides more consistent ball guidance as the hood moves.

### Cons

- Adds rollers, bearings, shafts, and additional maintenance points.
- Driven surfaces require careful speed and timing control.
- Wear materials may need frequent inspection or replacement.

## Dual-Purpose or Multi-Role Hood

A hood is reused for secondary tasks such as feeding, packaging, or climbing envelope constraints.

### Pros

- Reduces overall mechanism weight and volume.
- Shares actuators or structure with another function.
- Supports tighter packaging constraints.

### Cons

- Moving one function can interfere with the primary launcher function.
- Failure points may affect multiple robot functions.
- Packaging and control complexity can increase.
