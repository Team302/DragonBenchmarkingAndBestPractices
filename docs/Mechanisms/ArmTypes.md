# Arm Types



## Single-Jointed Arm

A single-jointed arm rotates around one fixed axis to move an intake or end effector between set angles. It is generally the simplest, lightest, and most reliable pivoting mechanism.

### Pros

- Dead-axle pivots support heavy side loads and reduce shaft twist.
- Lightweight tubing and pocketed cutouts reduce moving mass.
- A large sprocket or gear mounted near the pivot can isolate the gearbox from impact loads.
- Springs or gas struts can counterbalance gravity and reduce motor current.
- Absolute encoder feedback provides known position immediately after startup.

### Cons

- Gravity exerts maximum torque when the arm is horizontal.
- Arm length and end-effector mass strongly affect torque requirements.
- PID control alone may overshoot or sag when angle changes alter gravitational torque.

### Construction Guidance

- Clamp the pivot shaft to the robot superstructure and use flanged bearings in the arm.
- Use 2-by-1-inch aluminum box tubing and pocket it to reduce weight.
- Mount a large sprocket or gear at the pivot and drive it with chain and a planetary gearbox.
- Use constant-force springs, surgical tubing, or gas struts to counterbalance where appropriate.

### Gearbox and Torque Sizing

- Calculate worst-case torque for both arm center-of-mass and game-piece position:

  $$\tau = mgr$$

- Size the reduction so the motor uses only approximately 20–25% of stall torque to hold the arm horizontal.
- Typical reductions range from 40:1 to 100:1, depending on arm length and payload.

### Control and Software

- Combine a motor encoder with a 1:1 absolute encoder on the pivot axis.
- Use an arm feedforward term based on the arm angle:

  $$F_{gravity} = k_G \cdot \cos(\theta)$$

- Combine feedforward with a profiled PID controller or motion profile for repeatable setpoints.

## Double-Jointed Arm

A double-jointed arm uses two pivoting links in series, often paired with a wrist or roll joint. It provides substantial reach and folding flexibility inside the bumper perimeter, but creates heavy loads and complex controls.

### Pros

- Folds compactly inside the bumper box.
- Reaches around obstacles.
- Can reach multiple scoring heights or both sides of the robot.

### Cons

- Full extension creates high moment loads on the shoulder and elbow.
- Coupled links make tuning and collision avoidance difficult.
- Control complexity is significantly higher than for a single-jointed arm.

## 4-Bar Linkage

A 4-bar linkage uses two pivoting bars connected to a chassis tower and a floating coupler bar to move an end effector along a controlled arc.

### Pros

- **Parallel 4-bar:** Opposite links have equal lengths, keeping the end effector at a constant angle throughout the range of motion.
- **Non-parallel deploy 4-bar:** Different link lengths intentionally rotate the end effector and are commonly used for over-the-bumper intakes.
- **Virtual 4-bar:** A chain, belt, or cable loop between equal-sized sprockets achieves similar motion with a slimmer profile and less weight.

### Cons

- Geometry must be simulated before cutting metal to verify clearance and reach.
- An over-center linkage can lock or collapse unexpectedly.
- Left and right sides require rigid cross-tubes to prevent twisting.

### Construction Guidance

- Drive one lower pivot with a high-reduction gearbox, chain, or gears.
- Tie both sides together to prevent racking.
- Reference proven CAD models when selecting bearings, hard stops, and motor mounts.

## Double Reverse 4-Bar Linkage

A double reverse 4-bar linkage stacks two 4-bar linkages in opposite directions. It provides high vertical lift while keeping the end effector level and reducing horizontal arc swing.

### Pros

- **Parallelogram geometry:** The mounting plate remains flat and level at every height.
- **Reduced horizontal drift:** Opposing horizontal arcs cancel each other, producing straighter vertical travel.
- **Compact nested packaging:** The upper stage folds alongside or inside the lower stage.

### Cons

- Standard COTS axles can twist under load.
- Multiple joints can develop slop and compound across the mechanism.
- The structure requires substantial cross-bracing to prevent racking.
- Gravity produces maximum torque when the bars are horizontal.
- Large numbers of pivot joints require careful clearance management.

### Construction Guidance

- Use large-diameter shafts, shoulder bolts, or double-shear bearing blocks.
- Add rigid gusseted crossbars at the middle moving joint and other critical locations.
- Use springs or rubber bands to counterbalance gravity where appropriate.
- Consider mounting motors on the stationary base or middle joint based on moving-mass and backlash priorities.

## Pink Arm

Popularized by FRC Team 233, the Pink Arm is a mid-pivot telescoping arm with the axis of rotation near the middle of the outer stage rather than at the bottom.

### Pros

- Mid-pivot geometry reduces motor torque compared with an end-pivot arm.
- The arm can reach over the top of the robot and score on either side.
- Sheet-metal and tube construction allows individual sides to be unbolted for repair.

### Cons

- The bottom tail of the arm swings into the chassis.
- It consumes significant central chassis volume.
- It leaves less packaging space for intakes and low-mounted electronics.

## 2910 Arm

Refined by FRC Team 2910, the 2910 Arm is a low-pivot, compact telescoping arm designed for cycle speed and a low center of gravity.

### Pros

- The end pivot uses a low-profile A-frame and heavy-duty dead axle.
- Chassis-mounted gearboxes keep moving mass low and lower the robot's center of gravity.
- An active cascade extension provides rapid extension and retraction without relying only on springs.
- It commonly provides shoulder rotation, telescoping, and wrist degrees of freedom.

### Cons

- End-pivot geometry creates high cantilevered loads.
- It requires rigid bearing blocks and thick pivot plates.
- A front ballast counterweight may be needed to prevent tipping at full extension.

## 330 Arm

Named after FRC Team 330, the 330 Arm is a single-degree-of-freedom, single-jointed arm mounted high at the rear of the robot.

### Pros

- The high rear pivot allows the arm to sweep forward over the drivetrain.
- A single joint reduces weight and the number of control and failure points.
- Chain-and-sprocket drives provide high torque capacity and resist belt skipping.
- The sweeping motion can support both ground intake and high scoring.

### Cons

- Historical Team 330 designs have varied significantly, so strict archetype definitions can be misleading.
- A rigid arm cannot reach around obstacles as flexibly as a multi-jointed or extending mechanism.

## Sushi Arm

Popularized by FRC Team 7461, a sushi arm is a high-pivot, single-stage telescoping arm that stows vertically between supporting uprights. It is a specialized form of the classic 330-style arm.

### Pros

- A high end pivot allows the arm to swing over the robot perimeter.
- Single-stage telescoping provides additional reach without a full elevator.
- Vertical stowing keeps the arm protected inside the frame perimeter.
- A dead-axle pivot transfers bending loads to the structure while torque is transferred independently.

### Cons

- The arm requires a tall vertical superstructure.
- Telescoping stages add guidance, cable-routing, and failure points.
- It must maintain sufficient clearance while stowing and rotating.

## Extending Arm

Extending arms in FIRST Robotics Competition (FRC), most commonly built as telescoping arms, use nested aluminum tubes or multi-stage slides to reach high scoring targets or climb while staying compact inside the starting perimeter.

### Pros

- Uses an architecture similar to elevators.
- COTS options are available.
- Nested stages allow reach while maintaining a compact starting configuration.

### Cons

- Nested tubes can fail if they become bent.
- Sliding stages require proper support, guidance, and preload control.

### Common Architectures

- **Telescoping tube arms:** Nested aluminum box tubing, commonly 2-inch outer, 1.5-inch middle, and 1-inch inner stages, slides on roller bearings or low-friction plastic blocks.
- **Cascading or continuous elevators:** Parallel stages linked by chain, belt, or Dyneema-style cord move vertically or at a fixed angle.
- **Articulated arms:** Two or more rigid segments connected by powered joints reach over obstacles without linear slides.

### Actuation Methods

- **Active extension and retraction:** A motor drives chain, belt, cascade rigging, or rack-and-pinion gearing to extend and retract the arm.
- **Passive extension:** Constant-force springs extend lightweight stages automatically, while a motorized winch retracts the arm.
