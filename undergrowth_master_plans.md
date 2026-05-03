# Undergrowth — Master Design Document

## Area Overview

Undergrowth is an underground mechanical jungle — an ancient, partially functional irrigation infrastructure that was built around (or perhaps by) the jungle ecosystem it was meant to control. Enormous bioluminescent mushrooms grow through pipes. Roots crack concrete. Water that was once carefully routed now floods half-abandoned chambers.

The player arrives from Desolate Reach and immediately senses the shift: this place was *engineered*, but nature has been slowly eating it from the inside out.

### Tone & Atmosphere
- Industrial decay meets lush overgrowth — rusted pipes draped in moss, machinery lit by glowing fungi
- Cyan and green lighting dominates; orange braziers punch through for warmth
- Water is everywhere — as ambiance, as hazard, and as the area's central mechanical theme
- A sense of working infrastructure that is still partially operational; the player is navigating a living system, not ruins

### Core Mechanics Introduced / Featured
- **Water flooding** — rooms with elevated water levels; some with damage-per-second (toxic/acidic water)
- **Acid zones** — one dedicated acid maze
- **Energy beam puzzles** — two beam-based puzzles (Gridlock in StorageRoom1, Orb-activation in PurificationRoom2)
- **Lever-based blockade puzzles** — sequential gate removal (PurificationRoom1)
- **Validation gate system** — ValidationRobot gatekeepers before boss arenas
- **Power of Emerald** — ability unlock hidden in the Laboratory branch

### Enemies Roster
- IrrigationMechanic — worker-type enemy, common throughout
- Grovetender — guards control points
- TankGolem — heavy enemy in service halls
- Shieldflower, Cactus variants, WrigglingAppendage — environmental hazards
- OrbWeaver, WizardFrog, MossCreeper — garden/jungle enemies
- JungleWaspNest — spawner nest in Garden
- LostGardener — patrolling enemy in AcidMaze

### Bosses
1. **Void Shackler** (ElemacSpiritRoom, PlaythroughOrder 10300) — narrative encounter early; sets the stakes
2. **AeroKnight #1** (SecurityStation1, 11500) — first hard combat gate; access to second irrigation loop
3. **AeroKnight #2** (SecurityStation2, 12300) — second gate; opens path to Garden/final stretch
4. **OriswoodOverseer** (RespirationChamber, 13200) — area boss; living tree creature, full arena fight

### Global Area Properties
| Property | Value |
|---|---|
| LightPenalty | 10 |
| DefensePenalty | 10 |
| Min Dirt Health | 20 |
| Max Dirt Health | 21.67 |
| Boundary Tile Index | 8 (base) |
| Dirt Tile Index | 2 |
| Missing Tile Probability | 25% |
| Base Music | Ambiance_Cave_01 → UndergrowthLooped (after Void Shackler) |

---

## Rooms — In Playthrough Order

---

### 1. Undergrowth_ConnectingTunnel `[10000]`
**Status: In Progress**

Entry tunnel bridging Desolate Reach to the first Undergrowth room. Long horizontal corridor.

- Water level: 0.27
- 3D piping, moss, vines, mushrooms — first taste of the area vibe
- No enemies; pure atmospheric transition
- **Needs:** Finish dressing — confirm piping and foliage feel complete on both ends

---

### 2. Undergrowth_AccessVerification `[10100]`
**Status: In Progress**

First gated room. A ValidationRobot blocks a VoidGlyphBlockade (Light Blue). Player must defeat the robot to pass.

- Enemies: Shieldflower (×1), PoisonTotem
- Flag: `AccessVerificationValidationRobot`
- **Needs:** Combat dressing — room may feel sparse; confirm enemy count and spatial layout work for the gating feel

---

### 3. Undergrowth_HallwayToElemacSpiritRoom `[10200]`
**Status: In Progress**

Short connecting hallway to the early boss/event room. Mystical tone — bioluminescent mushrooms, EnergyPipe, SevenFonts lore text.

- Enemies: WrigglingAppendage (×2)
- **Needs:** Confirm lore text content; lighting atmosphere polish

---

### 4. Undergrowth_ElemacSpiritRoom `[10300]`
**Status: In Progress**

Void Shackler narrative encounter. VoidPrison containment arena. Orange-tinted dirt. Water level 0.2.

- ElemacSpirit NPC; VoidShacklerUndergrowthGasCloud
- Flag: `ElemacSpirit` — unlocks `UndergrowthLooped` music on defeat
- Music fades to silence on entry
- **Needs:** Confirm gas cloud placement and arena feel; verify VoidPrison bounds work for the encounter

---

### 5. Undergrowth_AcidMaze `[10400]`
**Status: In Progress**

The area's dedicated acid hazard room. Full maze layout with 10 DPS acid. Cyan-tinted global lighting.

- Enemies: Shieldflower (×6), Cactus variants (×8), LostGardener (×1, patrolling)
- Pickup: AcidMazePickup
- Boundary tile index: 10
- **Needs:** Maze geometry review — confirm navigation is interesting but fair; LostGardener patrol tuning

---

### 6. Undergrowth_SaveRoom1 `[10500]`
**Status: In Progress**

Standard save room. Flag: `SaveStation1`.

- **Needs:** Visual dressing pass (shadow overlay present; check if atmosphere matches)

---

### 7. Undergrowth_IrrigationChamber `[10600]`
**Status: In Progress**

Central hub room. Multi-level with shroom ledges (blue and purple). Connects to multiple irrigation branch rooms.

- Enemies: OrbWeaver, WizardFrog, MossCreeper (×2)
- 13 zones; complex layout
- Green global lighting (0.2, 0.99, 0.99)
- Big Grimy Walls, Pipes, shroom groups with 3D lights
- **Needs:** Navigation clarity review — 13 zones is large; confirm player routing to each branch is clear

---

### 8. Undergrowth_StorageRoom1 `[10700]`
**Status: In Progress**

Energy beam "Gridlock" puzzle. 4 beams (2H, 2V); solution requires mixing Yellow + Blue → Green orb activation.

- Water level: 0.479
- Breakables: ShroomPot, MossyUrn, DarkRuneUrn
- 3D: Big Green Shroom Group, Pipes, background walls
- **Needs:** Puzzle clarity — verify beam layout communicates the solution without being trivial; confirm urns feel natural

---

### 9. Undergrowth_SoakField `[10800]`
**Status: Stub**

High water level (0.646) environmental room. Currently minimal population.

- **Needs:** Full dressing and population pass — what is this room about? Should it have hazards, enemies, or be purely a traversal/atmosphere room? Water is high enough that it's a significant challenge even undecorated.

---

### 10. Undergrowth_IrrigationTank1 `[10900]`
**Status: In Progress**

Scenic room with a large IrrigationTank prop. Warm brazier lighting. Breakables.

- Objects: IrrigationTank, JungleBrazier, MossyUrn, DarkRuneUrn, BreakableJungleTools
- **Needs:** Confirm this reads as a "working part of the infrastructure" — is there enough context for the player to understand what they're looking at?

---

### 11. Undergrowth_PumpStation1 `[11000]`
**Status: In Progress**

First pump station. IrrigationPump as focal prop. Multi-level with JungleBraziers.

- Water level: 0.076
- Enemies: IrrigationMechanic (×1)
- Objects: Pipes (PipeBG2), ShroomPot, BreakableJungleTools
- **Needs:** Enemy count feels light — consider adding 1–2 more to justify combat stop

---

### 12. Undergrowth_IrrigationTankControl1 `[11100]`
**Status: In Progress**

Control panel room for the first tank loop. IrrigationControlMechanism as central interactable.

- Enemies: Grovetender (×1)
- Objects: WaterTanks (×2), particle effects, DarkRuneUrn, ShroomPot
- Cyan machinery light
- Boundary tile index: 9
- **Needs:** Confirm the control mechanism has clear player feedback; is it interactive or purely decorative?

---

### 13. Undergrowth_SaveRoom2 `[11200]`
**Status: In Progress**

Standard save room. Flag: `SaveStation2`.

- **Needs:** Dressing pass

---

### 14. Undergrowth_PurificationRoom1 `[11300]`
**Status: In Progress**

4-lever sequential puzzle. Green VoidGlyphBlockade gates removed in order. Water level high (0.711) with 5 DPS greenish toxic water.

- Enemies: Shieldflower (×3), WrigglingAppendage (×2), Cactus variants (×6)
- Flag: `PurificationRoom1Puzzle`
- Boundary tile index: 10
- **Needs:** Confirm lever order is visually communicated; water + enemies + puzzle together is high complexity — check difficulty balance

---

### 15. Undergrowth_ServiceHall1 `[11400]`
**Status: In Progress**

Industrial service corridor. ComputerShroom terminals, Sketchy Staircase background, machinery feel.

- Enemies: TankGolem (×1)
- Objects: Pipes, JungleBraziers, TallWeirdGreenBlueShrooms, Stalactite
- Boundary tile index: 12
- **Needs:** TankGolem alone may not be enough — consider a smaller enemy alongside it for variety

---

### 16. Undergrowth_SecurityStation1 `[11500]`
**Status: In Progress**

AeroKnight #1 arena. ShroomBossBackground. ValidationRobot gatekeeper + VoidGlyphBlockade (Green).

- Enemies: Shieldflower (×1), AeroKnight boss
- Music: AeroKnightFull → AeroKnightLoop
- Cross-slash bounds: (-3, 4) to (20, -12)
- Flag: `AeroKnight1`
- **Needs:** Arena geometry review — confirm cross-slash bounds have enough room; Shieldflower pre-boss should feel like a warmup, not a nuisance

---

### 17. Undergrowth_TestingChamber `[11600]`
**Status: In Progress**

Purple-tinted room. WaterTanks, BigPurpleShroomGroup. Pipes.

- Enemies: IrrigationMechanic (×1)
- Objects: DarkRuneUrns (×2)
- **Needs:** Room purpose is unclear — is this a lore beat, a side room, or a combat encounter? Single enemy feels thin. Consider expanding or clarifying function.

---

### 18. Undergrowth_PumpStation2 `[11700]`
**Status: In Progress**

Mirror of PumpStation1. Second loop's pump infrastructure.

- Water level: 0.076
- Enemies: IrrigationMechanic (×1)
- Objects: IrrigationPump, JungleBraziers, RockPillar, ElemacLight_Green, ShroomPot, BreakableJungleTools
- **Needs:** Same note as PumpStation1 — solo enemy is light; differentiate from PumpStation1 enough to not feel like a copy

---

### 19. Undergrowth_TankConnector `[11800]`
**Status: Stub**

Short connector from IrrigationTank2 to PumpStation2. Minimal content; shadow-based ambiance.

- Water level: 0.063
- **Needs:** Dressing pass — even a connector should have at least 1–2 breakables or ambient details to not feel empty

---

### 20. Undergrowth_IrrigationTank2 `[11900]`
**Status: In Progress**

Second irrigation tank room. Warm orange lighting.

- Objects: IrrigationTank (scale 1.85), JungleBrazier, MossyUrn, DarkRuneUrn, BreakableJungleTools
- **Needs:** Same beat as IrrigationTank1 — confirm the two tank rooms feel distinct enough

---

### 21. Undergrowth_IrrigationTankControl2 `[12000]`
**Status: In Progress**

Second control room. Flipped layout of IrrigationTankControl1. Grovetender guard.

- Enemies: Grovetender (×1)
- Objects: IrrigationControlMechanism (flipped), RockPillar, Stalactite, Shadow Square
- Cyan 3D light
- Boundary tile index: 9
- **Needs:** Confirm the mirrored layout reads as a different room, not just a copy — add distinguishing visual element

---

### 22. Undergrowth_PurificationRoom2 `[12100]`
**Status: In Progress**

Energy beam orb puzzle. Red + Blue → Purple orb activates. Green VoidGlyphBlockade removed on completion.

- Water level: 0.22; water damage 5 DPS; greenish water color
- Objects: Flowers (×2)
- Flag: `PurificationRoom2Puzzle`
- Boundary tile index: 10
- **Needs:** Decoration sparse (only 2 flowers) — needs enemy or atmosphere pass; confirm puzzle is distinct enough from StorageRoom1

---

### 23. Undergrowth_ServiceHall2 `[12200]`
**Status: Stub**

Mirror of ServiceHall1. Currently minimal content.

- Enemies: TankGolem (×1)
- **Needs:** Full dressing pass — same architecture and enemy type as ServiceHall1; needs clear visual differentiation and additional content

---

### 24. Undergrowth_SecurityStation2 `[12300]`
**Status: In Progress**

AeroKnight #2 arena. Structural mirror of SecurityStation1.

- Enemies: Shieldflower (×1), AeroKnight boss (flipped spawn)
- Music: AeroKnightFull → AeroKnightLoop
- Flag: `AeroKnight2`
- Leads to Sanctuary_UndergrowthEntrance
- **Needs:** Same geometry review as SecurityStation1; confirm the room doesn't feel like a straight repeat

---

### 25. Undergrowth_IrrigationOutlet `[12400]`
**Status: In Progress**

Long vertical shaft (14 zones stacked). Descends into the deep garden area.

- Objects: JungleWorkbenchTable, DarkRuneUrn, BreakableJungleTools, DestructibleRuinsJungle, ElemacLight_Green anchors
- Hard shadow at bottom
- **Needs:** Vertical traversal review — 14 zones is a long drop; needs rhythm of breakables/lights to guide the descent

---

### 26. Undergrowth_SaveRoom4 `[12500]`
**Status: In Progress**

Standard save room. Flag: `SaveStation4`.
*(Note: SaveRoom3 exists with flag `SaveStation3` but PlaythroughOrder is unconfirmed — may be a branch save room.)*

- **Needs:** Dressing pass; confirm placement makes sense before the Garden

---

### 27. Undergrowth_Garden `[12600]`
**Status: In Progress**

The area's showcase room. Large, lush, multi-enemy encounter in a full jungle garden.

- Enemies: Grovetender (×1), OrbWeaver (×1), JungleWaspNest (×1), WizardFrog (×1), MossCreeper (×1)
- Objects: 3D shroom groups (blue, green, purple, orange fungi), RockPillars, Stalactites, StoneCurveSteps
- Extensive foliage: mushrooms, grass, flowers, bushes, ivy, palm leaves
- Purple global lighting; varied 3D lights (cyan, green, orange)
- Connected to: IrrigationOutlet (up), WaterTransfer (left), RootMaintenance (down)
- **Needs:** Enemy positioning review — 5-enemy types in one room is a big encounter, confirm it plays well in the space

---

### 28. Undergrowth_WaterTransfer `[12700]`
**Status: In Progress**

High water corridor (0.584) connecting Garden to RootMaintenance.

- Objects: ElemacLight_Green, JungleBrazier, BreakableJungleTools, ShroomPot
- Boundary tile index: 12
- **Needs:** Confirm navigation at 58% water level is challenging but readable

---

### 29. Undergrowth_RootMaintenance `[12800]`
**Status: In Progress**

Maximum water level (1.0 — fully submerged). Large tree roots as primary visual element.

- Foreground and dirt-layer tree roots (z: -15)
- Connects: Garden, WaterTransfer, Laboratory, SaveRoom5, RespirationChamber
- **Needs:** Major pass needed — fully submerged room with only roots; needs enemies (aquatic), breakables, and hazards. Also see boss room debug note about blocking off the aquifer entrance from RespirationChamber side.

---

### 30. Undergrowth_Laboratory `[12900]`
**Status: In Progress**

Tech/scientific facility room. WaterTank + UndergrowthTankControlPanel. Connects to SpiritPowerRoom secret.

- Enemies: IrrigationMechanic (×1)
- Objects: WaterTank, UndergrowthTankControlPanel, Ground Foliage, Slab, palm leaves, JungleBrazier, ElemacLight_Green (×2)
- **Needs:** This room gates the ability pickup — does the environment communicate "there's something hidden here"? Consider visual tell toward SpiritPowerRoom.

---

### 31. Undergrowth_SpiritPowerRoom `[13000]`
**Status: In Progress**

Secret ability unlock. SpiritPowerupMonument — grants **Power of Emerald** (converts remaining shield → energy).

- ElemacSymbol with oscillation
- 3D orange-brown lighting
- Fancy Clean Walls background
- Flag: `LaboratorySecretPowerup`
- **Needs:** Confirm the ability feels good before leaving this room; visual ceremony is present (oscillating symbol) — verify it sells the moment

---

### 32. Undergrowth_SaveRoom5 `[13100]`
**Status: In Progress**

Pre-boss save room. Flag: `SaveStation5`. More elaborate than other save rooms.

- 3D prefabs: SaveStation, Curved Railings, PedestalCrown, Control Panel, SmoothRockyWall
- **Needs:** Confirm this feels like a "before the final boss" moment — should be calmer and more imposing than earlier save rooms

---

### 33. Undergrowth_RespirationChamber `[13200]`
**Status: Stub**

Area boss arena — OriswoodOverseer. Currently mostly empty.

- OrisTree at (16.46, -8.97); OriswoodOverseer spawns on trigger
- VoidGlyphBlockade (Gray) seals entry on activation
- Roam bounds: (17, 0) to (31, -17)
- Trigger zone: (13, -6) to (18, -10)
- Flag: `OriswoodOverseerDefeat`
- **⚠ Dev note:** "don't forget to block off the aquifer entrance"
- **Needs:** Full arena dressing pass — room is acknowledged as empty. Background, lighting, atmospheric details. Confirm aquifer entrance is blocked. Boss encounter tuning.

---

## Unresolved

- **Undergrowth_SaveRoom3** — exists with flag `SaveStation3` but PlaythroughOrder is unconfirmed. Likely a branch save room off the second irrigation loop. Verify placement.

---

## Room Status Summary

| Room | Order | Status |
|---|---|---|
| ConnectingTunnel | 10000 | In Progress |
| AccessVerification | 10100 | In Progress |
| HallwayToElemacSpiritRoom | 10200 | In Progress |
| ElemacSpiritRoom | 10300 | In Progress |
| AcidMaze | 10400 | In Progress |
| SaveRoom1 | 10500 | In Progress |
| IrrigationChamber | 10600 | In Progress |
| StorageRoom1 | 10700 | In Progress |
| SoakField | 10800 | **Stub** |
| IrrigationTank1 | 10900 | In Progress |
| PumpStation1 | 11000 | In Progress |
| IrrigationTankControl1 | 11100 | In Progress |
| SaveRoom2 | 11200 | In Progress |
| PurificationRoom1 | 11300 | In Progress |
| ServiceHall1 | 11400 | In Progress |
| SecurityStation1 | 11500 | In Progress |
| TestingChamber | 11600 | In Progress |
| PumpStation2 | 11700 | In Progress |
| TankConnector | 11800 | **Stub** |
| IrrigationTank2 | 11900 | In Progress |
| IrrigationTankControl2 | 12000 | In Progress |
| PurificationRoom2 | 12100 | In Progress |
| ServiceHall2 | 12200 | **Stub** |
| SecurityStation2 | 12300 | In Progress |
| IrrigationOutlet | 12400 | In Progress |
| SaveRoom4 | 12500 | In Progress |
| Garden | 12600 | In Progress |
| WaterTransfer | 12700 | In Progress |
| RootMaintenance | 12800 | In Progress |
| Laboratory | 12900 | In Progress |
| SpiritPowerRoom | 13000 | In Progress |
| SaveRoom5 | 13100 | In Progress |
| RespirationChamber | 13200 | **Stub** |
| SaveRoom3 | ??? | Unconfirmed |
