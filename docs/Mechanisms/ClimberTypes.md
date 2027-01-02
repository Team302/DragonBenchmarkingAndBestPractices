# Climber Types

## Elevator Climber

An elevator climber uses elevator stages to raise hooks or other climbing structures. The elevator may then retract or lower to lift the robot toward the attachment point.

### Attachment

- Hooks attach to a rung, bar, or other climbing structure.

### Pros

- Uses mechanisms similar to vertical elevators.
- Can provide controlled vertical movement.
- Suitable for repeatable climbs when aligned with a fixed structure.

### Cons

- Elevator stages add weight and packaging complexity.
- Alignment errors can prevent reliable hook engagement.
- The mechanism must remain rigid under the full robot load.

## Telescoping Climber

A telescoping climber extends tubes or a linear mechanism toward the climb point. After attachment, the mechanism retracts to raise the robot.

### Attachment

- Hooks attach to a rung, bar, or structure.

### Pros

- Stows compactly while keeping vertical reach when deployed.
- Extension and retraction provide clear and controlled motion.
- Can be combined with elevators or winches.

### Cons

- Telescoping stages require careful guidance and structural support.
- Bent or misaligned tubes can bind or fail.
- The attachment point must remain stable while the robot is lifted.

## Pivoting Climber

A pivoting climber rotates climbing arms or a linkage around a pivot. It can also grab a vertical structure or truss and pivot upward.

### Attachment

- Hooks attach to a rung, bar, or structure.
- An end effector grabs a vertical structure or truss.

### Pros

- Uses a simple rotational motion for deployment and lifting.
- Can be adapted to different contact surfaces.
- A high-mechanical-advantage linkage can reduce motor torque.

### Cons

- Attachment geometry and pivot placement strongly affect feasibility.
- Long pivoting arms create high moments and moving mass.
- The robot may swing or lose alignment during the climb.

## Winch Climber

A winch climber uses cable and a winch to pull the robot upward. It can be combined with an elevator, telescoping structure, or pivoting arm that deploys the hook.

### Attachment

- Hooks attach to a rung, bar, or structure.

### Pros

- Provides strong pulling force with a compact motor and gearbox package.
- Cables can wind around a drum with favorable packaging.
- The deployment mechanism can remain lightweight while the winch provides lifting force.

### Cons

- Cable routing and drum winding require careful design.
- Slack or cable overlap can cause uneven winding or release.
- The frame and attachment points must support high concentrated loads.

## Vacuum or Suction Climber

A suction climber uses vacuum or suction to attach to a flat surface and then rotates or extends an arm to lift the robot.

### Attachment

- Suction cups attach to a flat surface.

### Pros

- Does not require a rigid rung or external hook geometry.
- Can attach to large smooth surfaces.
- May provide adjustable attachment placement.

### Cons

- Dust, texture, scratches, or surface leaks reduce suction performance.
- Requires pumps, venturis, valves, tubing, and sealing components.
- Sudden vacuum loss can cause the robot to detach.

## Traversing Climber

A traversing climber uses multiple sets of arms or attachment points to climb up or move across the climbing structure.

### Pros

- Can move across multiple attachment points or levels.
- Provides flexibility for different climbing positions.
- Multiple mechanisms can redistribute loads.

### Cons

- Requires more moving parts and careful sequence control.
- Mechanisms must coordinate reliably while supporting the robot.
- Increased control and alignment complexity.

## Buddy Climb

A buddy climb uses arms or structures to support another robot, or extends arms under another robot and pivots to raise it.

### Pros

- Allows two robots to gain shared climb ranking points.
- Arms can be designed to support the partner robot with simple pivot or extension motion.
- May use existing climbing structure or robot mechanisms.

### Cons

- Requires coordination with a partner robot.
- The combined load may be much greater than a solo climb.
- The supporting arm must remain stable and avoid blocking the partner's robot or mechanism.

