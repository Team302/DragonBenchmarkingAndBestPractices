# Turret Types

## Direct Drive

A direct-drive turret connects the motor or gearbox output directly to the turret rotating structure.

### Pros

- Minimal drivetrain components between the motor and turret.
- Low backlash when bearings and couplings are rigid.
- Simple mechanical packaging and fewer moving elements.
- Easy to integrate absolute or relative position feedback.

### Cons

- The turret's speed range depends on the direct gearbox reduction.
- Direct connection concentrates lateral and impact loads at the motor or gearbox.
- Large torque loads may require a large or heavy gearbox.
- A high reduction may reduce turret speed.

## Belt Drive

A belt-drive turret uses belts and pulleys to transfer motor torque to the rotating turret structure.

### Pros

- Provides a large pulley ratio in a compact package.
- Allows the motor to be mounted away from the turret axis.
- Reduces moving motor mass and may lower center-of-gravity loads.
- Belt flexibility can reduce shock transferred to the gearbox.

### Cons

- Belt tension must remain controlled under load and vibration.
- Pulley alignment and belt tooth engagement are critical.
- Belts can skip or stretch if overloaded or improperly tensioned.
- Adds pulley, bearing, and tensioning components.

## Differential Drive

A differential-drive turret combines two actuators or one actuator with differential gearing to control turret position and related motion.

### Pros

- Can provide coordinated multi-axis motion from one differential mechanism.
- May allow a compact mechanism to control both turret rotation and another degree of freedom.
- Differential gearing can provide mechanical speed or torque advantages.

### Cons

- Complex mechanical and control behavior.
- Position feedback must account for both inputs or moving output stages.
- Backlash, slippage, and assembly tolerances can significantly affect repeatability.
- Faults or alignment changes in one input can affect the full mechanism.
