# Indexer / Serializer Types

## Rolling Floor

A rolling floor uses powered rollers or a moving floor surface to advance game pieces toward the launcher or end effector.

### Pros

- Simple and continuous game-piece movement.
- Can feed directly into an intake or shooter.
- Low-friction rollers tolerate reasonable game-piece misalignment.
- Easy to control with one or more motorized rollers.

### Cons

- Roller speed must be tuned to prevent jams or excess acceleration.
- Multiple pieces may move together instead of staying separated.
- Debris and game-piece compression can reduce roller traction.
- Additional sensors may be needed to detect or stop a piece at a specific position.

## Spindexer

A spindexer uses a rotating disk or indexing mechanism to separate, position, and sometimes orient game pieces.

### Pros

- Separates or rotates pieces for controlled feeding.
- Can improve alignment with a launcher or end effector.
- Provides repeatable angular positions.
- Useful when the robot must manage several pieces or specific piece orientations.

### Cons

- Rotating mechanisms require accurate center alignment and guidance.
- Packing multiple pieces can increase collision and jamming risks.
- Precision bearings, position sensors, and control software add complexity.
- Flexible game pieces may deform or shift during rotation.

## Dye Rotor

A dye rotor uses a rotor or rotating section to move and position game pieces. It is commonly associated with systems that repeatedly index pieces into a controlled output position.

### Pros

- Provides a mechanical transport and staging method.
- Can separate pieces while moving them toward the output.
- Repeatable rotor positions can support automated sequences.

### Cons

- Rotor geometry must match game-piece size and shape.
- High throughput can cause jams if feed and output speeds differ.
- Requires adequate containment and guidance around the rotor.
- Sensors and software may be needed to control exact staging positions.
