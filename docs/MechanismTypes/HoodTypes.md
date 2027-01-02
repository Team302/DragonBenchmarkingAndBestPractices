# Hood Types

| Type | Description | Pros | Cons |
|---|---|---|---|
| Fixed | Locked at one release angle, relying on flywheel RPM (and sometimes robot positioning or turret rotation) to change shot distance. Lowest mechanical complexity and fewer failure points, though shot arcs can get awkward at extreme ranges. |  |  |
| Passibe Deflector | A static curved guide (sometimes with launch wheels below rather than spinning up top) that deflects game pieces toward the goal |  |  |
| Rack-and-Pinion / Gear-Driven Hoods: | Uses a motor driving a gear rack or internal pinions for continuous angle control and high stiffness (e.g., rack-actuated shooter writeups on FRCDesign.org's Shooters guide). |  |  |
| Sector Gear / Linkage Hoods | Uses a motor with a sector gear or four-bar/linkages to sweep the arc, trading packaging space for mechanical advantage. |  |  |
| Linear Servo / Actuator Hoods | Compact, direct linear motion for quick angle adjustments without heavy gearboxes. |  |  |
| Pneumatic / Multi-Position Hoods | Snaps between discrete preset angles using pistons, solenoids, or mechanical catches/stops (for example, team 6328's multi-position hood setups documented on Littleton Robotics' Hood Modifications page and Littleton Robotics' Software and the Hood page). |  |  |
| Roll Top Desk | An FRC "roll-top desk" shooter hood is an adjustable, curved hood mechanism that bends along a track like a tambour door—letting you change launch angles without a bulky rigid arc. | • Flexible shell: Often 3D-printed (such as Onyx/nylon flexure) or thin polycarbonate/composite slats that can bend smoothly without snapping.
• Guided tracks: Pins (commonly aluminum dowel pins) or rollers ride inside curved grooves on the side plates to define the trajectory.
• Actuation & indexing: Driven by a rack-and-pinion, belt, or leadscrew on the back side, paired with an encoder or limit switch for repeatable angle control.
• Integrated rollers: Newer iterations sometimes carry top compression/guide wheels with the hood so ball contact stays consistent across angles. 
Saves vertical/envelope space, keeps a tight profile under low obstacles, and maintains a continuous guiding surface across angles.| Groove friction and debris can cause binding, flexure fatigue is a real failure mode under high ball throughput, and tolerances on curved slots are unforgiving. |
| Hooded Rollers / Active-Surface Hoods | Integrates idle or driven rollers (or grippier liners) along the hood arc to reduce friction, preserve ball speed, or tune spin/compression. |  |  |
| Dual-Purpose / Multi-Role Hoods | • Reused for secondary tasks (such as feeding from a specific angle or packaging into a climber/envelope constraint) when weight and space are tight.
 |  |  |
