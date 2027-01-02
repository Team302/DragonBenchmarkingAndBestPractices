# Intake Types

## Sliding Intake

A sliding intake moves horizontally toward or across a game piece. The intake may translate on rails, slides, or a pivoting carriage.

### Pros

- Can position rollers without moving the full intake vertically.
- Useful for widening the intake or collecting pieces offset from the centerline.
- Stays compact when retracted.

### Cons

- Slides add guide alignment and debris risks.
- Actuator force must overcome friction and game-piece loads.
- The extended width must remain within the robot perimeter or approved envelope.

## Slap-Down Intake

A slap-down intake pivots or drops rapidly from a stowed position to the floor.

### Pros

- Deploys into the field quickly.
- Stows vertically or inside the frame perimeter when raised.
- Uses a simple pivot and actuator architecture.

### Cons

- Fast deployment can create shock loads on pivots and bumpers.
- Gravity and impact loads require rigid pivots and hard stops.
- The intake can swing upward if the drive robot reverses or stops abruptly.

## 4-Bar Intake

A 4-bar intake uses a linkage to lower, deploy, and raise the roller assembly while controlling its orientation.

### Pros

- Controls the intake angle throughout its range.
- Can keep rollers parallel to the floor during deployment.
- Stows compactly while providing substantial deployment reach.

### Cons

- Linkage geometry requires careful simulation and prototyping.
- Joint slop can reduce deployment repeatability.
- Parallel 4-bars and reversing 4-bars require accurate left and right synchronization.

## Under-Bumper Intake

An under-bumper intake deploys game pieces from beneath or through the lower bumper area.

### Pros

- Keeps the game pieces close to the robot chassis.
- Can support a low and protected intake profile.
- Works well for ground collection when bumpers and frame height allow it.

### Cons

- Bumper clearance and floor profile strongly affect performance.
- Compression and debris can interfere with the intake opening.
- A low mechanism is vulnerable to impacts and carpet debris.

## Through-Bumper Intake

A through-bumper intake passes game pieces through a designed opening in the bumper assembly.

### Pros

- Provides a direct path from the field to the intake and indexer.
- Can avoid large over-bumper extension.
- Allows compact integration with bumper structure.

### Cons

- The bumper opening must remain rule-compliant and mechanically rigid.
- The opening can reduce bumper coverage or introduce impact risks.
- Bumper deflection and robot alignment affect game-piece entry.
