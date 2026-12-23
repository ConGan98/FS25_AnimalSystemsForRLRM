# Change log

## 0.0.5.0 (beta)

The first public version. The list covers what changed since the last test version, 0.0.4.0.

**You now need all of these:** Realistic Livestock RM (1.5.0.0 or later), You're Grounded, More Animal Husbandries Possible, **Cow Breeds Pack for RLRM** and **Sheep Breeds Pack for RLRM**. Get the latest of both breed packs from their GitHub releases pages.
Single player only. Don't run it with Animal Herding Lite or Pasture Grazing System.

### New buildings and vehicles

#### Robot dairy barn (voluntary milking)

- 2 GEA robots, 64 cubicles and 9 for dry cows, in the mod's build mode under Milking
- Cows go to the robots by themselves when about a third full, get meal there, go less at night, and walk through if not due
- Cows queue in the cross passage; overdue cows are pushed and put on a "to fetch" list
- Feed along both outside walls, a slatted cross passage, and a dairy on the side with its own 40,000 l tank
- Way home through one-way double gates and foot baths
- Four special pens, each its own herd: separation, dry cows, calving 1 and calving 2
- A selection gate after each robot leads to the separation pen and its crush (the gates don't sort cows yet)
- Fitted-out robot room and dairy (pumps, tank, cooling and wash units, lights), with doors that open
- With milking off, the robots are just for show

#### Universal lean-to

- Snaps to the side of a dairy A, straw, calf or sheep shed, or stands alone with its own back wall
- Pick its use in Customise: open store, 4 calf pens of 9, 4 calving pens, or a calf hut bay with 12 snapped places
- Tube lights on a switch, dirt, and the same cladding and colour options as the sheds

#### Calf hutches (JFC style)

- Single hutch with a run (1 calf under 3 months) and super hutch with a run (up to 8 calves under 6 months)
- Colour (green, white or grey) and a tipping or fixed hutch, both changeable later
- Rear vent lid, straw tipped, blown or left as a bale, and milk feeders on the runs
- Manure builds as a heap in the run; on a shed floor, tip the hutch or fork it out
- With the Temperature setting on: inside temperature, a "Hot" warning, and (set to On) higher BRD risk in chilly or hot hours
- Older calves are refused, with a warning when a calf outgrows its hutch

#### Sheep shed

- For sheep and goats: a straw bed with a manure heap for a front loader, one herd a side, 50 a side
- Feed gates over a raised trough, a water trough in each bay, and room for wool or goat-milk pallets on the apron

#### GEA robot feed pusher

- DairyFeed F4800 and its charging station, in the shop
- Drive it yourself or let it run on its own: it pushes feed back to the trough
- Draw its routes in build mode (Paths > Robot tracks)
- Auto mode runs every few game hours, docks itself, goes home to charge, and stops for players and vehicles

#### Tyre feed pusher

- A cheap tyre on a pallet toe, for a front loader or telehandler (needs Feed push-up on)

#### Calf milk trolley

- Push it, fill it at any milk point, and pour from a gun into calf pen and hut milk boxes

### Feeding

- **Feed push-up** setting (Off, 20, 35 or 50%): cows push feed into a ridge on the passage, to be pushed back with a loader bucket, the robot or the tyre pusher
- Feed stores now hold half a game day, so you fill twice a day. They follow days per month and RLRM's food scale
- Robot and parlour meal follows the milk: 1 l of feed per 10 l (was a fixed 4 l)
- Calves on milk drink their own RLRM amount instead of a flat 8 l a day
- Taller milk points at the calf shed pen gates, so a hand bucket can tip milk in
- The trough shows silage, hay or grass instead of always forage

### Milking

- Placing a dairy shed, robot shed or parlour with "Cows must be milked" off asks to turn it on

### Dairy cubicle sheds

- **Working Lely Luna cow brush**: the arm swings onto the cow's back and the roller spins. Dirty cows use it more
- Lying cows no longer overlap the next cubicle
- End cubicles now get a side entry

### All sheds

- New buy options: outside floods (dusk to dawn), plain wall sheets in the roof colour, and steel frame colour (galvanised, red, black or dark blue)
- **Customise a placed building**: change its options in place, paying or getting back the difference, with the animals kept in
- Animals no longer sink under a shed floor over dug ground
- Landscaping now works right up to buildings
- A shed's outdoor pad no longer paints over a neighbour's floor
- Beef shed: room by age, with an overcrowding warning

### Moving animals

- **Whole shed** is one choice in Transport and as a rotation's home. Each animal goes back to its own pen (old rotations need their home picked again)
- Health lost after a move is now put back properly after arrival

### Animal movement and animation

- Animals lean into turns, back off a trough before walking away, and step forward while grazing
- Turns keep in step with the animation, and no more walking on the spot when stopping
- Each animal has its own bedtime and waking time
- Smoother stops, head turns and restarts, and herds no longer move in step
- Feed bucket followers queue properly and stop at the hold
- Animals walk into a gate on a curve, lined up on the lane, then walk a few metres into the pen
- In sheds, animals no longer cut through columns, hurdles or troughs

### Grazing and pastures

- Grass on our pastures now counts properly, so the productivity shown matches the milk made
- Grass regrowth reworked: it grows by season, soil and grazing, and not in winter
- The grass reading drops straight after mowing
- Soil recovers under light grazing and wears under heavy grazing; rain wears it more
- Sharper Pastures tab map
- Rotation rest is set in months, and a rotation houses the herd if no paddock has enough grass
- The overstock warning only comes with under a day of grass left; new worn-ground warning
- Trough water now costs money, and hand-watered pens show their water

### Wool and shearing

- A fleece grows for 12 months, then stops
- Sheep past RLRM's drawn limit are shorn with the rest
- Sheep and Angora coats now follow the wool actually on them, and change when it does

### Add-ons

- Other modders can make their own sheds and robot sheds on ours. The guide and examples will be a separate download on GitHub
- New GIANTS Editor tools: set up a ready-made shed to run as ours, or place each animal in a livestock trailer

### Fixes

- Animals walking home from the crush, shearing box or robots end up inside the pen
- No more rain inside the parlour
- Calves are no longer put down in the calf shed passage
- Lying cows no longer poke through walls
- Animals at the crush with no way home walk into the yard
- Lots of menu wording fixes
- The burdizzo no longer wipes a bull's fertility gene
- Animals change model when they grow into a new age band, without a reload
- Turning instant productivity off puts the game's own values back

### Rotary milking parlour

- 28 stalls in the style of a GEA DairyRotor. Cows walk on, eat while milked, back off at the exit and go out through a foot bath
- Collecting yard in three sizes, holding 40, 64 or 91 cows
- Entry gate on the milker's button, clusters that move, a milk and a wash mode, sounds and working screens
- Milk tankers can collect from it
- On the way out: drafting gate, held pen and crush, or buy it without them
- Roof, wall and steel colours, plain or boarded cladding, floodlights

### Goat milking and a goat parlour

- New **Goats must be milked** setting: each dairy doe holds her own milk, and kids drink first
- **Hektor 1x12 rapid exit parlour** (build mode, sheep sheds tab): bring the does in from the Milking tab
- They walk in, you put the clusters on, feed them, then lift the front and they go out to a drafting gate
- Drafted goats can walk into its built-in shearing box
- Meal bin, milk tank, working screens and sounds
- Every milk tanker can now carry goat milk

### Lambing shed

- A new two-span shed: in-lamb pens, mothering-on pens, 18 lambing pens, a lamb nursery and a straw store
- Muck goes where the sheep are; fork out the lambing pens and nursery by hand
- Lambs follow their mother when you move her
- Optional: due ewes go into lambing pens, and ewes and lambs move on after about 2 days
- The same colour, door, cladding and light options as the other sheds

### Cattle crush

- Remodelled in detail, with a weighing system you can buy it with or without
- Self-locking or manual yoke, a rump bar, and a standard or long race
- **Curved races**: two U-bends and a quarter bend
- Holding areas built for you: funnel pens or a half-round forcing pen with a swinging gate
- Choose the pen walls: rails, yard gates, half-sheeted, concrete or precast, plus invisible runs
- It can snap against a shed wall
- Cows walk in on one smooth line, and pack up naturally in a crowded pen
- All the cattle fences, posts and gates are remodelled to match

### Shearing box

- Remodelled in detail, with a new weigh monitor
- Standard or long race, and a drop gate that works by itself or with R
- Anti-backing gates, Alt+C to run sheep through or pick which are called up
- Yard hurdles: galvanised, sheeted, mesh, timber or black plastic
- Holding areas: funnel pens, a bugle (U-turn) yard or a half-round forcing pen
- It can snap against a shed wall
- All the sheep hurdles are remodelled

### Drafting and foot baths

- Ready-built loading pens, and the drafting layout can be mirrored
- Foot baths get dirty and power wash clean

### Handling box

- A new wheeled box for calves up to 12 months, sheep and goats, with a side door and optional weigh scales
- A drawbar on every box, so you can tow it (Alt+B)

### Handling animals

- **Headcollar**: the halter now puts a fitted headcollar on cattle, sheep and goats
- A led animal walks at your right side, with the rope in your hands
- **Tie up** a led animal to a rail or gate on our fences and sheds (Alt+T)
- **Alt+R** to hold an animal and walk it, or carry a lamb, kid or young calf under your arm
- **Dehorning**: a disbudding iron for calves and kids held in the handling box. Highlands and buffalo keep their horns
- Bigger lambs, kids and grown sheep and goats now have to be held to be treated ("Stock need holding" setting)
- **Spray can marks** made for animals: letters, numbers, stripes and dots, side marks on sheep and goats, tail paint on cows

### Temporary pens

- Draw a cattle or sheep pen inside any building, or in the open, when your sheds are full
- Straw bed, manure for a loader, and pack it away at its gate when empty
- Calf hurdles with a milk feeder, and a feed table outside a feed barrier

### Troughs and feeders

- Wall water trough, wall hay rack, sheep water trough and more feeders to place

### Map barns (Witcombe)

- The map's cow barn, parlour barn and sheep barn run as Animal Systems sheds

### Pastures joined to a shed

- Draw a pasture up to a shed's outside cow gate and the two are joined; posts snap to the concrete
- Leave the gate open and stock go out to graze, and come in at night, in bad weather, for feed or for milking
- Gate switch on the Pastures tab, and two settings for night and weather

### Animals react

- They step aside for the vehicle you drive; the horn moves them all. Shed stock are used to the feeding tractor
- Hungry animals walk up to freshly tipped feed
- Out in the field they shelter from heavy rain, turn their tails to the wind and find shade in heat

### Temperature (off by default)

- Each pen shows what it feels like and how comfortable the stock are
- Set to On, long cold or hot spells bring more illness, slower growth and less milk

### Sounds

- Lambs and kids sound young, each animal has its own voice, and herds call in bouts and by the hour
- Footsteps suit the animal's size and the ground

### Trailers

- Animals keep their spot, load in the order they climb on, and are sized by their model
- They put their heads down under a low deck or roof

### Menus and languages

- Realistic Livestock's pen list is sorted and labelled; R on the Pastures tab opens it on that pen
- 21 languages besides English (machine translated; a few have some English left)

### Performance

- The regular stutter every 10 seconds is much smaller
- Animals cost less each frame, especially far away or standing still

### More fixes

- Fixed a crash when showing lanes on game version 1.26
- Refused moves no longer mix up animals' tags and names
- Animals redrawn by Realistic Livestock no longer show double
- Lone animals and far-off herds no longer freeze, and arrivals no longer lie down just inside the gate
- You can sell a tractor with a loaded trailer hitched
- Horses the mod runs can be ridden
- The foot bath cures foot rot at the vet's chance

### Good to know

- The log is now quiet. **Before reporting a problem**, turn on Debug logging (Settings, Debug), save, load again and repeat it, then send log.txt
- The zip now includes a licence and credits
- Please use the official zip: the mod tells you if your copy is renamed, unzipped or changed

### Known issues

- Cows can still walk through an open gate
- A cow at an inside fence corner can get snapped back a little
- Animals arriving in a shed may turn and pause briefly
- Robot barn: no paint, cladding or dirt options, no feed push-up, calving pen 1 has no outside gate, and fetching and catch-up screens are still to come
- Robot tracks only show with a track tool in hand, with no help page yet
- In a pen the mod doesn't run, Realistic Livestock draws no animals after its fence is moved until you reload (its own bug)

### New and lightly tested: please try these

These are built but not fully checked in game. Tell us what you find.

#### Buildings and sheds

- Robot barn rooms, doors and selection gate
- Calf hutch extras (colours, straw, milk, manure, temperature), lean-to change of use
- Beef shed room by age and Free mode
- Dairy shed buy options, doors, roof colours, manure and slurry lid
- Lambing shed: dirt and weather, muck look, buy options, moving ewes and lambs
- Rotary: buttons, speed, walking on, yard, screens, tanker, way out and drafting
- Hektor goat parlour as a whole
- Witcombe map barns
- Ready-made shed setups from GIANTS Editor

#### Crush, box and handling

- New crush and shearing box models, and hurdles
- Crush or box against a shed wall, mirrored drafting
- Shearing box drop gate, run-through, call-up filter and anti-backing gates
- Switching holding area walls after placing
- Headcollar, leading and tying up
- Holding and walking a grown ewe or goat

#### Animals and pastures

- Pasture-shed gate menus
- Fresh feed, temperature and its effects
- Trailer sizing and heads down
- Pack goats' coats, horns and tags; spray mark colours and shapes
- New animal sounds

### Also lightly tested

- Grazing warnings, grazed patches and rain wear
- Hand-watered pens
- Calf milk amounts and calf shed changes
- Trough feed look, end cubicle side entry
- Performance for far-away animals
- Move, redraw and disease fixes, and the small fixes (burdizzo, age models, instant productivity, selling tractors, horse riding)
- Realistic Livestock pen list
- Translations
- The pop-up for a renamed, unzipped or changed copy
