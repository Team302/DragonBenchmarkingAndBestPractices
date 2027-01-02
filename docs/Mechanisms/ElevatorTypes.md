# Elevator Types

FRC robot elevators are categorized by stage count and rigging architecture. The two most common multi-stage rigging architectures are cascading and continuous elevators. Elevators may also use chain, timing belt, cord or Dyneema, powered retraction, or rotating stages.

## By Stage Count

### Single-Stage Elevator

A single-stage elevator uses one moving carriage on fixed uprights.

#### Pros

- Simple and mechanically rigid.
- Fewer bearings, stages, and rigging paths.
- Easier to manufacture, tension, and service.

#### Cons

- Maximum reach is limited by starting height and the carriage stroke.
- A fixed upright height may restrict packaging or reach.

### Multi-Stage Elevator

A multi-stage elevator uses two or more nested stages to multiply vertical reach beyond starting height.

#### Pros

- Provides substantially more travel while remaining compact when retracted.
- Supports high-reach mechanisms in a limited starting envelope.

#### Cons

- Increased weight, bearing count, and stage alignment requirements.
- Rigging tension and stage interference become more important.
- Center-of-mass height can rise quickly during extension.

## By Drive and Transmission

### Chain and Sprocket

Chain and sprocket drives are common in single-stage elevators and COTS elevator kits.

#### Pros

- Durable and straightforward to package.
- COTS sprockets and chain are widely available.
- Tensioners allow relatively simple adjustment.

#### Cons

- Chain and sprockets add rotating mass.
- Chain stretch and sprocket alignment affect consistency.
- Tensioning hardware is required.

### Timing Belt

Timing belts provide quiet, low-backlash linear motion and are often used with in-tube or external elevator drives.

#### Pros

- Quiet operation.
- Low backlash with properly tensioned pulleys.
- Belt routes can support compact elevator packaging.

#### Cons

- Pulley alignment is critical.
- Belt tension must remain within the operating range.
- Constant-force springs or counterbalances may be needed to support gravity loads.

### Cord or Dyneema

High-strength cord or Dyneema is used with drums and rigging for lightweight multi-stage elevators.

#### Pros

- Very light and compact.
- Can create efficient cascade or continuous rigging routes.
- Suitable for large reach with limited moving mass.

#### Cons

- Cord stretch can require periodic tensioning.
- Routing hardware and drum capture must prevent cord release.
- Tensioning and replacement are more critical than with chain or belt.

## Cascading Elevator

A cascading elevator moves stages together at distances related to their parent stage. COTS parts and cable-routing patterns are widely available.

### Pros

- Proven and commercially supported architecture.
- Straightforward to scale from available COTS components.
- Mechanical behavior can be predictable when rigging is correct.

### Cons

- Additional stages can create width and cable-routing constraints.
- The center of mass rises quickly as stages extend.
- Three or more stages may require careful routing and tension control.

## Continuous Elevator

A continuous elevator uses rigging that moves inner stages before the full elevator stack. The carriage remains near the top of the stack for a larger portion of the travel.

### Pros

- Often scales to additional stages more easily.
- Can reduce the required drive reduction for some configurations.
- Supports compact nested stage movement.

### Cons

- Rigging routes are more custom and complex.
- Mid-travel stage positions may be less intuitive.
- Incorrect routing can make stage motion indeterminate or uneven.

## Powered Return-to-Home or Differential Elevator

Powered return-to-home elevators actively pull stages upward and downward instead of relying only on gravity or springs. Differential variants can combine vertical lift with arm or carriage motion.

### Pros

- Actively controls retraction rather than relying on gravity.
- Differential systems can coordinate multiple motions.
- May improve repeatability and stage positioning.

### Cons

- Requires additional motors, cables, belts, or mechanical routing.
- Differential systems add control and programming complexity.
- The mechanism may become less fault tolerant if one actuation path fails.

## Rotating Elevator

A rotating elevator adds a rotational degree of freedom or rotates a carriage or stage as it moves vertically.

### Pros

- Enables a carriage to reach around obstacles or switch orientation.
- Can reduce the need for an additional arm or wrist.
- Supports game-piece or scoring flexibility.

### Cons

- Rotation adds torsional loads and packaging requirements.
- The moving center of mass can affect robot stability.
- Controls and cable routing become more complex.
