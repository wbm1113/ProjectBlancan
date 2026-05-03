### Undergrowth_ConnectingTunnel `[10000]`

**Undergrowth — ConnectingTunnel** | Playthrough Order: 10000

This room is the player's first breath of Undergrowth — no enemies, no hazards, just the area announcing itself. The corridor runs long and horizontal, the ceiling lowering slightly at its midpoint as a tangle of roots and cracked conduit forces the player to duck through. The ambient light shifts here: the warm dust-tones of Desolate Reach bleed out behind the player while cyan bioluminescence bleeds in ahead, sourced from mushroom clusters pushing through the pipe joints. A shallow sheet of water covers the floor — not enough to slow movement, but enough to catch the light and remind the player that water is the system's currency. Drainage grates are visible underfoot; residue staining on the lower walls implies the channel has run higher before. The piping should read as *still functional* — no ruptures yet, just moss threading the seams and ivy tracing the conduit runs.

Dressing should be densest at the Desolate Reach end (transition anchor) and the Undergrowth exit (arrival signal), with a slightly sparser midpoint so the room breathes. A pair of orange braziers near the far exit provide warmth against the cyan wash and ground the player before AccessVerification.

---


### Undergrowth_AccessVerification `[10100]`

**Undergrowth — AccessVerification** | Playthrough Order: 10100

The room announces itself as a checkpoint, not a fight. The far wall is dominated by a VoidGlyphBlockade in pale blue — its glow the coldest light in the room, cutting across the cyan-green ambient wash. A single ValidationRobot stands in front of it, motionless until the player crosses an invisible threshold; the stillness is intentional, giving the player a moment to read the space before the encounter triggers. The floor is cracked concrete with shallow drainage channels running toward a grate in the near wall — no standing water, but the staining makes clear this passage is part of the irrigation system's outer perimeter. A Shieldflower and a PoisonTotem are placed on the approach side of the blockade, not as a gauntlet but as environmental pressure: they punish rushing the robot without clearing sight lines first. Urns along the side walls give the player something to break and a small resource return after the fight. The room should feel like passing through a functioning checkpoint that has been half-reclaimed — ivy threading through the grate, a cracked pipe dripping a slow bead of water down the blockade's frame — operational, but only just.

```


### Undergrowth_HallwayToElemacSpiritRoom `[10200]`

**Undergrowth — HallwayToElemacSpiritRoom** | Playthrough Order: 10200

The hallway narrows deliberately after the clinical geometry of AccessVerification — low ceiling, walls threaded with `ivy_04.png` and clusters of `mushroom_42.png` whose caps pulse with soft bioluminescent blue-green, the first time the area feels genuinely *alive* rather than operational. An `EnergyPipe.png` runs the length of the upper wall, its conduit faintly humming, feeding something ahead. A SevenFonts lore inscription is set into the left wall mid-passage — weathered but legible, hinting at whoever tended this system before the overgrowth took hold. Lighting here should break from the cooler checkpoint tone behind the player: warmer cyan, slightly elevated mushroom-glow intensity, no braziers yet — that warmth belongs to the spirit room ahead.

Two WrigglingAppendages anchor themselves to the floor at staggered intervals, less a combat encounter than a reminder that the ecosystem is watching. The player should be able to clear them without burning resources — this is a tonal transition, not a test. `liana_12.png` hangs from the ceiling in loose curtains, partially obscuring the far door until the player moves through, making the ElemacSpiritRoom's entrance feel like a reveal. Keep breakables sparse: two or three urns tucked against the pipe wall are enough to reward a searching eye without cluttering the corridor's quiet momentum.


### Undergrowth_ElemacSpiritRoom `[10300]`

**Undergrowth — ElemacSpiritRoom** | Playthrough Order: 10300

Music drops to silence the moment the player crosses the threshold — not a fade, a cut. The chamber opens wider than the hallway prepared them for: a circular arena with a shallow water table (level 0.2) pooling across orange-tinted dirt, the surface catching bioluminescent reflections from mushroom clusters ringing the outer walls. This is not a combat room that happens to have decoration; it is a tended space, something cared for, and the VoidPrison boundary should feel like it was placed here deliberately rather than improvised. The ElemacSpirit NPC anchors the center — brief, quiet, purposeful dialogue before the containment field closes. `IrrigationPump.png` and `liana_12.png` dress the far wall, grounding the room in the irrigation spine without crowding the arena floor.

The VoidShacklerUndergrowthGasCloud drifts in slow arcs, its movement legible rather than frantic — the encounter is meant to feel like an exorcism, not a brawl. Gas cloud placement should favor the arena's upper half so the shallow water remains a traversal texture rather than a dodge obstacle. On defeat, `UndergrowthLooped` music unlocks and bleeds back in gradually, the room exhaling. The bioluminescent palette here — cool cyan-green against the warm orange dirt — is the tonal signature this room sets; SpiritPowerRoom near the end of the sequence should echo it deliberately so the player registers the callback.


### Undergrowth_AcidMaze `[10400]`

**Undergrowth — AcidMaze** | Playthrough Order: 10400

The room announces itself through smell before sight — a sickly cyan haze drifts at floor level, and the acid pools glow with a flat, chemical light that has nothing bioluminescent about it. This is not the garden's warmth; it is infrastructure gone wrong. The maze is built from cracked concrete channels and overgrown root-walls, acid pooling in the low corridors while dry elevated ledges thread above them. The routing problem is the room: the player must read the geometry, identify the safe paths, and move deliberately. Shieldflowers and Cactus variants are placed not as combat encounters but as positional hazards that force the player off the obvious dry route and back toward the acid — they are obstacles in a navigation puzzle, not a fight. The LostGardener patrols a mid-maze corridor at a pace calibrated to create timing windows, not to block progress entirely. AcidMazePickup sits at the far end behind the densest routing decision, reward for patience. Urns are scattered on the upper ledges; breaking them gives the player something to do while they read the next corridor. Cyan global lighting flattens depth and makes the acid pools harder to read at a glance — intentional, but the maze geometry must compensate with clear silhouette contrast on the safe ledges.

```


### Undergrowth_SaveRoom1 `[10500]`

**Undergrowth — SaveRoom1** | Playthrough Order: 10500

The player steps out of the acid maze's chemical haze into something that actually breathes. The save chamber is a low, wide alcove with a vaulted concrete ceiling cracked through by a single thick root that runs the full span — too deliberate-looking to be accidental, as if the system grew it there on purpose. Bioluminescent spores drift from mushroom clusters along the base of the walls, and a pair of orange braziers flank the save station, their warm light cutting through the ambient cyan. A dry drainage channel runs along the near wall, its concrete stained with the residue of water that used to move through here; it is still now, but the grating at its far end hums faintly, suggesting the system hasn't forgotten it. No enemies. A few breakable urns are tucked near the root base — small rewards for the player who looks. The room should feel like the infrastructure exhaling: still operational, still tended, but momentarily quiet.

---

```


### Undergrowth_IrrigationChamber `[10600]`

**Undergrowth — IrrigationChamber** | Playthrough Order: 10600

The player enters the spine of the system. After the quiet of SaveRoom1, the IrrigationChamber opens into a tall, multi-level hub where the infrastructure is unmistakably *operational* — cyan-lit pipes run floor to ceiling, water channels the player can hear before they can see, and shroom ledges in blue and purple push through grating at irregular heights, each one ringed by its own soft 3D glow. The green global tint (0.2, 0.99, 0.99) sits heavy here; this is the deepest the palette has gone so far. Drainage residue stains the lower walls in dark bands, marking where the water level has cycled up and down over time. Multiple branch exits are visible from the entry point — routing clarity is the room's primary design obligation, so each exit should be framed by a distinct visual anchor: a large pipe elbow, a control panel, a root cluster. The player should be able to read the hub before committing to a direction.

Combat is present but not the focus. An OrbWeaver holds the upper tier, a WizardFrog patrols a mid-level platform, and two MossCreepers occupy the lower channel floor — pressure without gauntlet. Urns and `Big Rubble Pile.png` fragments are scattered across the lower level for player rhythm. The room's identity is navigational: a living junction that the player will pass through more than once.

---


### Undergrowth_StorageRoom1 `[10700]`

**Undergrowth — StorageRoom1** | Playthrough Order: 10700

The player steps out of the IrrigationChamber's vertical bustle into a lower, more enclosed space — a storage alcove that the system uses, or used, for something. The water sits at roughly mid-shin height, a shallow film across the floor that catches the green glow from above and turns the whole room faintly luminous. Three oversized mushroom clusters push up through cracked floor grating, their caps brushing the ceiling and doubling as soft platforms. Pipes run horizontally across the back wall, one of them visibly weeping a slow cyan drip. This is a room that breathes before the SoakField ahead demands the player slow down.

The Gridlock puzzle occupies the room's center: two horizontal and two vertical energy beams cross at a shared orb node. Neither beam color alone activates it — the player needs to route Yellow and Blue onto the same target to produce a Green match. The beam emitters are visible from the entrance, so the solution is legible on inspection, but the crossing geometry means the player must think about order before touching anything. Breakables — a ShroomPot wedged under a pipe joint, a MossyUrn half-submerged near the far wall, a DarkRuneUrn tucked behind the rightmost mushroom cluster — reward exploration and give the room texture without cluttering the puzzle sightlines.

```


### Undergrowth_SoakField `[10800]`

**Undergrowth — SoakField** | Playthrough Order: 10800

The water here isn't a hazard so much as a condition — the entire chamber sits under 0.646 of standing water, deep enough that the player spends most of it submerged, movement sluggish, shots rising in slow arcs through the green-lit murk. This is the spine's exhale room: after StorageRoom1's enclosed combat beat, SoakField opens up laterally, a wide irrigation basin whose original purpose is still legible — channels cut into the far walls feed the water in, and a grated drainage outlet on the low end is clearly not keeping up. Bioluminescent mushrooms have colonized the upper ledges above the waterline, their spore-light diffusing down through the surface in shifting cyan columns. A pair of IrrigationMechanics wade through the shallows on slow patrol routes, less aggressive than usual — they're working, not guarding. The traversal challenge is the water itself: the player must manage their position relative to the surface to shoot effectively, surfacing to engage and submerging to dodge. Scatter `liana_12.png` and `ivy_04.png` across the upper walls, `mushroom_42.png` clusters on the ledges, and `Rocks_Vegetation.png` along the basin floor. A few urns sit half-submerged near the drainage grate — reachable, but awkward.


### Undergrowth_IrrigationTank1 `[10900]`

**Undergrowth — IrrigationTank1** | Playthrough Order: 10900

The chamber opens around a single massive irrigation tank — cylindrical, riveted, still pressurized enough that the joints weep slow trickles of water down its flanks and into the drainage channels cut into the floor. This is infrastructure at rest but not at idle: the tank is doing something, holding something, and the player should read that immediately. Warm brazier light catches the condensation on the tank's surface and throws amber reflections across the cracked concrete walls, grounding the room after SoakField's cool submerged murk. Ivy has threaded through the upper grating; a cluster of mushrooms has colonized the base of the tank where the drainage channels pool. The room is scenic by design — a moment to understand what the irrigation spine is actually built around before PumpStation1 puts the machinery in motion.

Combat pressure is minimal: one or two IrrigationMechanics on patrol routes around the tank's circumference, present because the infrastructure needs tending, not because the room is a fight. Breakables are clustered near the drainage channels — MossyUrn and BreakableJungleTools scattered as if left mid-shift. The tank itself should read as the room's answer to the player's implicit question: *what are all these pipes connected to?*

---

```


### Undergrowth_PumpStation1 `[11000]`

**Undergrowth — PumpStation1** | Playthrough Order: 11000

The first pump station is a multi-level chamber built around a working `IrrigationPump.png` — a hulking piece of infrastructure mounted mid-room, its cycling rhythm audible as a low mechanical thud that the player feels before they see the source. The water level sits just above ankle-depth (0.076), enough to catch the cyan ambient light in slow ripples but not enough to impede movement — the room reads as *operational*, not flooded. Pipes run floor-to-ceiling along the back wall; drainage channels cut into the lower tier carry water toward grating in the far corner. A `ShroomPot` cluster sits on the upper platform beside a pair of orange braziers (`JungleBraziers`), grounding the industrial space with warmth. `liana_12.png` and `ivy_04.png` trail down from the ceiling joins where roots have found the pipe seams. Breakable maintenance equipment is scattered on the lower tier — a proposed *undergrowth tool rack — new* asset replacing the unmanifested BreakableJungleTools reference, giving the player something to smash for rhythm and small rewards.

Combat is light but intentional: two IrrigationMechanics (up from one) patrol the split levels — one on the lower tier near the pump housing, one on the upper walkway. The vertical split means the player has to choose an approach angle; neither fight is hard, but the room shouldn't feel like a free pass after IrrigationTank1's pressurized stillness. No puzzle, no new hazard — this is a clean mechanical beat before IrrigationTankControl1 introduces a control-point dynamic.

---


### Undergrowth_IrrigationTankControl1 `[11100]`

**Undergrowth — IrrigationTankControl1** | Playthrough Order: 11100

The player steps into a compact control chamber where the infrastructure finally shows its face: two `IrrigationTank.png` units flank the room's center, their surfaces beaded with condensation that catches the cyan machinery light in slow drips. The `IrrigationControlMechanism.png` occupies the back wall — a panel of switches and pressure gauges that should read as *operational*, not decorative. Its feedback must be unambiguous: when the player interacts, something in the room visibly responds — a water level shifting, a valve-release particle burst, an indicator light cycling from amber to green. A single Grovetender patrols the space with deliberate authority, positioned to force the player to deal with it before reaching the panel; this is a guardian, not a random encounter. A `DarkRuneUrn` sits near the entrance as a small breakable reward, and a `ShroomPot` occupies a corner, its bioluminescent glow softening the hard machinery light into something almost tended. The room's tone sits between functional and alive — pipes route visibly overhead, `ivy_04.png` threading through the gaps, and a low ambient mist clings to the floor around the tanks.

This room lands directly before SaveRoom2, so the Grovetender should feel like a punctuation mark — one clean, earned fight — rather than a grind. Keep the space tight and readable.

---


### Undergrowth_SaveRoom2 `[11200]`

**Undergrowth — SaveRoom2** | Playthrough Order: 11200

The save station sits in a narrow antechamber off the irrigation spine — a deliberate pocket of stillness between the control work of IrrigationTankControl1 and whatever the purification system ahead demands. A single brazier burns low to the left of the save point, its orange warmth cutting the ambient cyan that bleeds in through a grated vent above. Dry channels run along both walls, their concrete stained with the residue of water that used to route through here; a few `mushroom_42.png` clusters have pushed up through the channel joints, bioluminescent caps providing soft fill light at floor level. `liana_12.png` drops from the ceiling in loose coils, and `ivy_04.png` traces the seam where the back wall meets the floor — the overgrowth is present but not aggressive, as if the room has been kept marginally clear by something still tending the space. No enemies, no hazards. Two or three `ruin_43.png` fragments lean against the far wall as incidental clutter, giving the player something to look at while they breathe. The room should feel like a maintenance alcove that the system has quietly claimed — operational enough to trust, organic enough to remind the player where they are.


### Undergrowth_PurificationRoom1 `[11300]`

**Undergrowth — PurificationRoom1** | Playthrough Order: 11300

The player steps out of SaveRoom2's narrow stillness into a chamber that announces its purpose immediately: four lever housings line the walls at irregular heights, each connected by visible conduit runs to a central Green VoidGlyphBlockade, and the floor is submerged under 0.711 of greenish water that moves with a slow, sickly luminescence — not decorative, not clean. This is purification gone wrong, or purification working exactly as intended on something that shouldn't be purified. The water carries 5 DPS, so the player cannot simply wade and fight; they need to read the room before committing. Residue staining on the upper walls marks the high-water line from a previous cycle, and cracked conduit sections drip steadily into the pool below, reinforcing that the system is still running even as it corrodes itself.

The lever sequence is the room's spine. Visual communication is non-negotiable: each lever should have a numbered glyph or a lit indicator above it so the correct order is discoverable through observation, not trial-and-error attrition. The Shieldflowers and Cactus variants occupy the elevated platforms between levers — stationary hazard-enemies that force the player to clear a path before operating each lever, while the WrigglingAppendages patrol the submerged floor to punish lingering. Combat here is light management, not a brawl; the water and the puzzle are doing the heavy lifting. A few `IrrigationControlMechanism.png` props and `EnergyPipe.png` runs on the upper walls anchor the room's industrial identity. Scatter `mushroom_42.png` clusters near the waterline and `ivy_04.png` threading through cracked wall sections to keep the overgrowth present without softening the hazard read.

```


### Undergrowth_ServiceHall1 `[11400]`

**Undergrowth — ServiceHall1** | Playthrough Order: 11400

The corridor announces itself as a working space: ComputerShroom terminals glow cyan-green along one wall, their displays still cycling readouts that no one has checked in years. Overhead, stalactites press down through cracked ceiling panels, and the pipe runs visible in the background carry real pressure — the faint mechanical hum is not ambiance, it is the system doing its job. The floor is dry here, a deliberate contrast to the flooded lever-work of PurificationRoom1 just behind the player; what water passed through this hall left its mark in long residue stains running toward a drainage grate at the far end, but the channel itself is clear. Orange braziers bracket the terminal cluster, pulling the industrial cold into something grounded. Urns are scattered near the machinery — maintenance debris, not treasure.

The TankGolem occupies the corridor's mid-section, slow and deliberate, using the tight horizontal space to force the player into a rhythm of positioning rather than open aggression. A pair of IrrigationMechanics patrol the terminal end — they are not reinforcements, they are workers who happen to be in the way, and their patrol routes should feel like maintenance rounds rather than a coordinated defense. The room's identity is a *cycling, operational service corridor* — still running, recently occupied, drilled through by roots that haven't won yet.

```


### Undergrowth_SecurityStation1 `[11500]`

**Undergrowth — SecurityStation1** | Playthrough Order: 11500

The chamber opens wider than anything in the service corridor behind it — a proper arena, not a hallway. The ShroomBossBackground fills the rear wall with dense bioluminescent canopy, and a ValidationRobot stands motionless at the far gate, the green VoidGlyphBlockade pulsing behind it like a held breath. A single Shieldflower is rooted near the center of the floor, its petals half-open: not a serious threat, but enough to demand the player commit to a position before the real encounter begins. The geometry should confirm the cross-slash bounds (-3, 4) to (20, -12) give the AeroKnight full diagonal range without clipping the ceiling or pushing the player into a corner — the room needs horizontal breathing room more than vertical. Braziers on the flanking walls provide warm grounding light against the cool canopy glow, and cracked conduit runs along the floor edges, residue-stained but dry, a visual reminder that this checkpoint still sits inside the irrigation system even as it functions as a security threshold. Once the Shieldflower is cleared, the tone should shift: the ValidationRobot activates, the AeroKnight music rises, and the blockade makes clear that something is being protected here — not guarded carelessly, but locked behind a system that still works.


### Undergrowth_TestingChamber `[11600]`

**Undergrowth — TestingChamber** | Playthrough Order: 11600

The TestingChamber reads immediately as something set apart from the irrigation spine — the purple tint bleeds into every surface, cast by a cluster of oversized bioluminescent mushrooms growing directly through the tank housings along the back wall. Pipes run overhead in a low canopy, some capped and pressure-sealed, others dripping condensation into shallow channels that stain the floor with mineral residue. The room feels like a quality-control node: water was sampled here, tested, measured. The single IrrigationMechanic on patrol is not guarding anything combative — it is *checking readings*, moving between the tanks in a short loop. The player should feel they have stepped sideways out of the operational flow, into a room that monitors it.

Combat is minimal by design — this sits between SecurityStation1's validation encounter and PumpStation2's heavier mechanical pressure, and the player needs a breath. The IrrigationMechanic and two DarkRuneUrns are sufficient active content; the room earns its place through atmosphere and lore legibility. Add a third urn tucked behind one of the tank housings as a small reward for exploration. The tanks themselves should appear partially drained, with a visible waterline residue marking a higher historical level — the system is still cycling, but output here has been reduced.

```
IrrigationTank.png          — existing prop, use ×2–3 along rear wall
mushroom_42.png             — cluster at tank bases, purple-tinted via lighting
liana_12.png                — overhead pipe dressing
ivy_04.png                  — creeping up tank housings
Shadow.png                  — overlay to deepen the purple cast in corners
```
`undergrowth waterline residue decal — new` (staining on tank interior walls at mid-height)


### Undergrowth_PumpStation2 `[11700]`

**Undergrowth — PumpStation2** | Playthrough Order: 11700

Where PumpStation1 was cycling and pressurized, PumpStation2 has tipped past equilibrium — the water level here sits noticeably higher, lapping at the base of the central pump housing and leaving a dark tideline stained across the concrete walls. The chamber is quieter for it: the mechanical churn is muted by the water mass, and the single `IrrigationPump.png` visible through the murk lists slightly off its mounting bracket, still running but clearly fighting the load. Roots have threaded through the grating overhead and hang in loose curtains, catching the green wash from the `ElemacLight_Green` fixtures. The `JungleBraziers` burn lower here — not extinguished, but struggling against the ambient damp — and their orange glow barely reaches the far wall where a cluster of `ShroomPot` mushrooms has colonized a cracked conduit seam.

The single IrrigationMechanic patrols a narrow dry shelf above the waterline, which means the player must choose: engage from the shelf (cramped, limited mobility) or drop into the flooded floor and fight slow. `BreakableJungleTools` and a `RockPillar` clutter the shelf, giving the Mechanic partial cover and the player something to smash for rhythm and minor reward. No puzzle, no second enemy — the water is the second enemy. Keep the room's identity as the flooded counterpart to PumpStation1's active cycling.


### Undergrowth_TankConnector `[11800]`

**Undergrowth — TankConnector** | Playthrough Order: 11800

The passage between IrrigationTank2 and PumpStation2 is dry — conspicuously so after the flooded weight of the chamber behind the player. The concrete floor carries the memory of water rather than the thing itself: rust-brown residue staining runs in parallel channels toward a drainage grate mid-room that no longer drains anywhere useful, and a low tideline of mineral deposit marks the wall at roughly knee height, evidence of a water level this corridor hasn't seen in some time. The near-darkness here is structural, not threatening — a single brazier mounted on the far wall casts just enough orange warmth to read the room, and bioluminescent fungal growths have colonized the grate itself, their pale cyan light rising from below like something breathing. The water level is negligible: a thin film collects near the grate, nothing more.

Content is intentionally sparse. One or two `IrrigationMechanic` enemies patrol the length of the corridor — present because the infrastructure still needs tending, not because this is a combat room. Scatter a handful of breakable urns along the walls, clustered near the drainage grate where a worker might have left equipment. No puzzle, no gate. The room's job is transition and tonal breath: the player reads the dry channels, registers the residue, and understands the system is still managing water even here — just unevenly.

---


### Undergrowth_IrrigationTank2 `[11900]`

**Undergrowth — IrrigationTank2** | Playthrough Order: 11900

Where IrrigationTank1 presented its tank as a working centrepiece — lit, attended, cycling — IrrigationTank2 presents one that has been *overwhelmed*. The tank here (scale 1.85, same chassis) is half-submerged in its own overflow: water has crept up from a cracked base seal and now sits at mid-chamber depth, forcing the player to wade. The warm orange from the JungleBraziers fights the cyan ambient and loses — the water surface catches the light in broken ripples, making the room feel like something in the process of being reclaimed rather than tended. Roots have threaded through the upper pipe connections; `liana_12.png` and `ivy_04.png` drape the tank's shoulders. Two IrrigationMechanics patrol the dry upper ledges, unable or unwilling to enter the water — the player can use the flooding as cover or be slowed by it, that choice is the room's mechanical identity. MossyUrns and BreakableJungleTools cluster on those same ledges as breakable rewards for players who clear high before going low. No puzzle, no secondary hazard — the flooded floor is the statement. The room's job is to make the player feel the system tipping past the point of maintenance, one chamber at a time.

```


### Undergrowth_IrrigationTankControl2 `[12000]`

**Undergrowth — IrrigationTankControl2** | Playthrough Order: 12000

The player steps into a room that mirrors IrrigationTankControl1's bones but reads immediately as its troubled counterpart. Where the first control room hummed with purposeful operation, this one has been running too long without oversight: the `IrrigationControlMechanism` (flipped) sits beneath a slow, persistent drip from a cracked ceiling conduit, and a dark residue stain fans out across the floor tiles beneath it — evidence the system here has been cycling something it shouldn't. The cyan 3D light is present but dimmer at the edges, pooling toward the mechanism rather than filling the chamber, and `Shadow.png` overlay pushes the far corners into genuine obscurity. A `RockPillar` and stalactite frame the approach, narrowing the sightline so the Grovetender isn't visible until the player commits to entering. That Grovetender isn't patrolling — it's stationed directly in front of the control panel, facing it, as though monitoring a readout. The player has to displace it to interact with the mechanism. Scatter two or three breakable urns along the near wall and layer `ivy_04.png` across the upper conduit housing to signal that the overgrowth has been here longer than the last maintenance cycle. The room's identity is: *a control point that's still being watched, but not by anyone who can fix what's wrong.*

---


### Undergrowth_PurificationRoom2 `[12100]`

**Undergrowth — PurificationRoom2** | Playthrough Order: 12100

The player enters through a low archway into a chamber that smells of process — not rot, but chemistry. Shallow greenish water sits at ankle-depth across most of the floor, its 5 DPS a quiet threat rather than a crisis, and faint bioluminescent residue stains the channel walls where cleaner water once ran through. Two `IrrigationControlMechanism` props flank the central puzzle apparatus, and a pair of flowering plants push through cracked tile near the drain grate — the only sign anything organic was ever meant to thrive here. The energy beam puzzle occupies the room's core: a red emitter and a blue emitter on opposing walls, their beams crossing at a floating orb that glows dull violet until the player routes both correctly, at which point the Purple orb activates and the Green VoidGlyphBlockade retracts. One or two IrrigationMechanics patrol the water-level floor, not guarding the puzzle aggressively but making the player manage positioning while standing in the current. Post-solve, the room should feel quietly resolved — the hum of the system dropping a register, the blockade gone, the water still cycling. Scatter a few `mushroom_42.png` clusters and `liana_12.png` drops along the upper walls to keep the overgrowth present without crowding the puzzle sightlines.


### Undergrowth_ServiceHall2 `[12200]`

**Undergrowth — ServiceHall2** | Playthrough Order: 12200

Where ServiceHall1 hums and cycles, ServiceHall2 has surrendered to the water. The chamber is flooded to mid-torso depth — a slow, murky green that catches the bioluminescent spore-drift from mushrooms colonizing the upper pipe runs. The TankGolem doesn't patrol here; it stands, partially submerged, anchoring itself against a collapsed conduit that has been leaking long enough to stain the entire eastern wall with mineral residue. The player enters already slowed by the water and must read the Golem's position before committing — fighting heavy while submerged, with the area's baseline defense penalty biting, is the room's real pressure. A pair of drainage grates on the floor are fully blocked by root intrusion, explaining visually why the flooding is permanent. Urns cluster near a half-sunken `JungleWorkbenchTable` along the western wall, still above the waterline, rewarding a careful approach. Overhead, `liana_12` and `ivy_04` hang low enough to brush the water's surface, and `mushroom_42` clusters push through the ceiling grating, their glow the only warm light in a room that has no braziers — cold, operational, and slowly losing the argument with the water.


### Undergrowth_SecurityStation2 `[12300]`

**Undergrowth — SecurityStation2** | Playthrough Order: 12300

The chamber mirrors SecurityStation1 in structure but not in feeling. Where the first station felt like a checkpoint still in use, this one has been overtaken — roots have split the rear wall and pushed through the ceiling grating, and the bioluminescent canopy they form overhead gives the arena a faintly ceremonial quality, as though the infrastructure has been reclaimed for something else's purpose. A single Shieldflower anchors the approach corridor, its bloom turned toward the entrance like a sentry that replaced the one that used to stand here. Orange braziers burn low on both walls, warm against the cyan root-glow — the player should feel the contrast before the fight begins.

The AeroKnight spawns from the far end, flipped orientation from its first encounter, forcing the player to reconsider approach geometry they thought they'd mastered. The room's differentiation from SecurityStation1 comes through decoration density and overgrowth intrusion rather than layout change — more root coverage, more cracked conduit sections along the upper walls, the sense that the system is further along in being consumed. After the fight, the exit forward opens toward IrrigationOutlet and the first toxic water the player will encounter; this room should feel like a threshold, not a repeat.

---


### Undergrowth_IrrigationOutlet `[12400]`

**Undergrowth — IrrigationOutlet** | Playthrough Order: 12400

The shaft drops fourteen zones straight down — the player's first real plunge into the deep system, and the moment toxic water enters the vocabulary. Each descent tier should feel like a stage: the upper zones are still recognizably part of the irrigation spine, with `IrrigationPump.png` housings bolted to the walls and `ivy_04.png` threading through cracked conduit joints, but the light quality shifts as the player descends — cyan ambience giving way to a sickly, dim green at the bottom where a shallow toxic channel collects at the base of the shaft. `JungleWorkbenchTable.png` and scattered `DarkRuneUrn` breakables punctuate the mid-tiers, giving the player something to interact with on the way down and breaking the visual monotony of a raw vertical drop. A hard shadow overlay at the bottom signals the transition before the player lands — the darkness is not empty, it is *deep*. Rhythm is the design priority here: place a brazier or bioluminescent mushroom cluster (`mushroom_42.png`, `mushroom_29.png`) every three to four zones so the descent feels guided rather than freefall. No enemies are needed in the shaft itself; the toxic water at the base and the disorienting drop are pressure enough. The room's job is transition — the player arrives in the spine's industrial logic and lands in something older and wetter.


### Undergrowth_SaveRoom4 `[12500]`

**Undergrowth — SaveRoom4** | Playthrough Order: 12500

The player arrives here still carrying the weight of the IrrigationOutlet's descent — the first toxic water, the long drop, the system's uglier face. This room should register as a held breath: a small, dry antechamber where the infrastructure has been deliberately maintained. The walls are clean concrete with residue staining low along the baseboards, evidence that water levels here were once higher but have since been drained and kept back. A single `IrrigationControlMechanism.png` panel sits dormant on the far wall — not interactive, just present, a quiet signal that someone tended this space and still does. Overhead, `liana_12.png` and `ivy_04.png` drape in from cracks in the ceiling but don't reach the floor; the overgrowth is held at the threshold. Two or three orange braziers provide warm grounding light against the ambient cyan, and a scatter of `mushroom_42.png` clusters at the base of the save station anchor the room in Undergrowth's living palette without overcrowding it.

No enemies. No hazard. The save station is the entire mechanical content. The room's job is to let the player feel the Garden waiting just ahead — warmer, stranger, purposeful — before they step into it.

---


### Undergrowth_Garden `[12600]`

**Undergrowth — Garden** | Playthrough Order: 12600

The player steps out of SaveRoom4's held-breath quiet into the largest, warmest space in Undergrowth — and the system's original purpose becomes legible. This is what the irrigation infrastructure was built to sustain: a vaulted chamber where bioluminescent mushroom clusters (blue, green, purple, orange) rise between cracked concrete pillars, palm canopy spreads overhead, and root structures thick as columns have long since claimed the floor. Orange braziers anchor the room's warmth against the cyan-green ambient glow; the purple global tint overhead gives the canopy a depth that reads as alive, not decorative. Dry channels run along the lower floor — the water that feeds this room arrives through controlled conduits, not flooding — and residue staining on the stone steps marks the tideline of a system still cycling.

The encounter is the room's heaviest since SecurityStation2: a Grovetender holding the center control point, an OrbWeaver threading the upper canopy, a JungleWaspNest anchored mid-room generating pressure, a WizardFrog on an elevated stone curve step, and a MossCreeper patrolling the floor. Five types is a genuine peak — position them so the Grovetender and WaspNest are not simultaneously in the player's face on entry; the Grovetender should be visible but gated behind the first wave of pressure. Breakable urns and RockPillars give the player cover and rhythm. No puzzle here: the room's purpose is the encounter and the revelation of what Undergrowth was always growing.


### Undergrowth_WaterTransfer `[12700]`

**Undergrowth — WaterTransfer** | Playthrough Order: 12700

The corridor hits the player immediately: water at chest height, the ceiling low enough that the bioluminescent canopy of Garden is gone, replaced by dripping concrete and the gurgle of active channels routing flow somewhere deeper in the system. This is infrastructure in motion — not a flooded accident but a managed transfer, and the player feels the difference in how the current nudges them laterally as they push through. ElemacLight_Green strips run along the upper walls in a faint operational pulse, and JungleBraziers mounted at intervals give just enough warm anchor light to keep the space readable without softening its pressure. Roots have threaded through the ceiling joints and hang into the water, obscuring sightlines and forcing the player to read the room carefully before committing to a path.

Combat is light by design — one or two IrrigationMechanics wading through the same water the player is in, their movement equally slowed, making timing and positioning the actual challenge rather than raw aggression. ShroomPots cluster near the walls as breakable rewards, and a scatter of BreakableJungleTools along the floor gives the player something to clear while they navigate. No puzzle, no gate — WaterTransfer's job is to sustain the system's momentum between Garden's warmth and RootMaintenance's tighter mechanical register, and the 58% water level should feel like the corridor is *working*, not drowning.


### Undergrowth_RootMaintenance `[12800]`

**Undergrowth — RootMaintenance** | Playthrough Order: 12800

The room is fully submerged — maximum water level, no air pocket, no reprieve. The player enters already swimming, and the first thing they register is scale: enormous tree roots descend from above and anchor into the floor, splitting the chamber into irregular corridors that force routing decisions rather than a straight push. The roots are not decoration; they are the architecture. Bioluminescent growth clings to them in pale cyan-green streaks, providing just enough ambient light to read the space without relieving its weight. Residue staining on the concrete behind the roots marks where the water level once sat lower — this chamber was not always like this. Something changed, and the system adapted around it.

Enemies here are aquatic: two or three WrigglingAppendages anchored to root surfaces act as stationary hazards that constrict swimming lanes, while a pair of MossCreepers patrol the mid-column spaces between root clusters. No TankGolem, no ranged casters — the water is doing the attrition work, and the room respects that. Breakable root-fiber clusters (treat as environmental breakables, equivalent to pillars) block two secondary passages, rewarding players who drill or shoot through them with loot caches tucked behind the root wall. The connection to RespirationChamber should be gated on the far side — a root-mass door blocker that only clears after the Laboratory flag is set, closing off the aquifer entrance per the boss room debug note.


### Undergrowth_Laboratory `[12900]`

**Undergrowth — Laboratory** | Playthrough Order: 12900

The player steps out of the drowned root corridors into a room that reads immediately as *purposeful* — this space was designed, not grown into. A WaterTank dominates one wall, its cyan-lit interior still cycling, water level visibly maintained by an UndergrowthTankControlPanel that hums with residual activity. Two ElemacLight_Green fixtures cast pools of green-white light across cracked floor slabs, and a single JungleWorkbenchTable holds equipment that implies ongoing study rather than abandonment. Ground foliage has pushed through the seams between slabs; palm fronds hang from a conduit overhead. One IrrigationMechanic patrols a short route between the tank and the control panel — not guarding the room aggressively, but tending it, which is the tell that something here still matters. The combat beat is light by design: the player has just survived a fully submerged chamber and needs a moment to read the space.

The visual pull toward SpiritPowerRoom should be embedded in the control panel itself — one panel readout or indicator light that doesn't match the others, a faint bioluminescent glow bleeding from a seam in the wall behind the tank, something that rewards a player who pauses after clearing the mechanic. The room's discovery payload is environmental, not combat-gated: the player learns that this system was being *monitored*, and the thing being monitored is through that wall.

```


### Undergrowth_SpiritPowerRoom `[13000]`

**Undergrowth — SpiritPowerRoom** | Playthrough Order: 13000

The room is quiet in a way that feels chosen, not empty. Walls are clean — unusually so for this deep in the system — and the orange-brown lighting sits warmer than anything the player has passed through since the Garden. An oscillating ElemacSymbol pulses at the chamber's center, slow and deliberate, bioluminescent cyan threading through its rotation like the same glow the player half-noticed in the ElemacSpiritRoom much earlier in the sequence. That earlier space felt tended but unexplained; this one delivers the answer. A few strands of `liana_12.png` frame the upper corners — not overgrowth, just presence — and a scatter of `mushroom_42.png` along the base of the walls keeps the room rooted in Undergrowth's living system without competing with the monument. No enemies, no hazards. The SpiritPowerupMonument grants the Power of Emerald: remaining shield converts to energy, a mechanic that reframes every fight ahead. The ceremony needs to land — the oscillation, the warm light, the silence — so implementation should confirm the symbol's animation reads clearly at room scale before locking. One brazier on each side wall, unobtrusive. The room earns its stillness.


### Undergrowth_SaveRoom5 `[13100]`

**Undergrowth — SaveRoom5** | Playthrough Order: 13100

The chamber opens wider than any previous save room, and the player feels it immediately — not as threat, but as weight. Curved railings frame a raised platform where the SaveStation sits beneath a PedestalCrown, the whole arrangement reading less like a rest stop and more like a threshold. The walls are smooth stone, deliberately finished, a contrast to the cracked conduit-work the player has been navigating since IrrigationOutlet. A single Control Panel stands dark and unpowered to one side — not interactive, just present, a reminder that something operational once ran through here and has since gone quiet. Orange braziers anchor the platform's corners, their warmth the same register as SpiritPowerRoom's lighting one step back, so the player carries that tone forward rather than losing it. Bioluminescent ivy traces the upper walls in slow cyan pulses — sparse, not decorative excess — and a low fog layer sits at floor level, reinforcing stillness without obscuring the space. No enemies, no hazards, no puzzle. The room's only job is to make the player stop, feel the scale of what they are about to enter, and save.

```
liana_12.png         — ivy traces on upper walls
ivy_04.png           — secondary vine dressing, lower registers
Ground Foliage 1.png — floor-level organic ground cover around platform base
Shadow.png           — overlay layer, deepen corners away from brazier warmth
```


### Undergrowth_RespirationChamber `[13200]`

**Undergrowth — RespirationChamber** | Playthrough Order: 13200

The room is quiet in a way that feels earned. After SaveRoom5's threshold ceremony, the RespirationChamber offers no enemies, no puzzle, no demand — just the system breathing. Water moves through a wide, shallow channel cut across the floor, slow and clean, catching the cyan ambient light in long reflections that ripple across the ceiling. Roots have grown down through the upper concrete in thick braided columns, not cracking but *holding*, as though the structure and the overgrowth reached an agreement here. A pair of orange braziers flank the far passage, warm against the green-tinted walls, marking the direction forward without urgency. The aquifer entrance on the north wall is sealed — a heavy conduit gate, overgrown at the seams, clearly not meant to be opened. Bioluminescent spores drift from the root columns in slow pulses. The player can break a few scattered urns near the channel edge; that's the full extent of agency the room offers. No blockades, no triggers. The OriswoodOverseer's arena waits on the other side of the far door, and this room's only job is to make the player stop, look, and breathe before they walk through it.
