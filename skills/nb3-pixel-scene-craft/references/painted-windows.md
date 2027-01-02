# Road 3: painted window by window

The way to a place that looks painted by hand from far **and** from near, in which people walk, sit and disappear behind things.

Proven on three places: a glasshouse library of two floors with a garden (1616 x 976 art pixels, 27 seats, about 85 pictures, a little over US$2), a hill park with a lake, cliffs and a tea house (1920 x 1200, 21 seats, 152 pictures, about US$3.80) and a cafe on a pier with a street, a garden, a beach, a jetty and a lighthouse (1914 x 1140, 53 seats, 56 pictures, US$1.40). All have morning, sunset and night, and people walk in them behind things, at 60 pictures a second on a computer (a real phone was not measured). The first two were drawn, thrown away and drawn again until they held. **The cafe is the first place made in the order of section 1 from the first day, and it took about a third of the park's pictures.** What is still open there: its corner was tried on a page of its own, not in the game and not by us on a real phone.

![the same corner: ground laid back to one colour per material, and finished](../samples/game/flat_to_final.webp)

**The idea in four sentences.** One place is painted as *one* ground, in small windows that each see their finished neighbour. Everything that moves, is sat on or hides people is a thing of its own. Small things are painted *inside* the finished scene, so light and colour fit by themselves. Space comes first, then beauty: a door in the wrong place stays wrong, however well it is painted.

**Take it when** there is an image model at hand and the place shall look rich when somebody zooms in. **Do not take it when** nothing may be paid, or when the shadows must turn with the sun: that is Road 1. Here sunset and night are the day picture in other colours, with real pools of light round the lamps.

Contents: 0 The bar, and one standard for each kind of thing · 1 Order of work · 2 Space · 3 The pictures you send · 4 Ground in waves · 5 Things · 6 Small things · 7 Taking it over · 8 Rules of drawing · 9 In front, behind, seats, night · 10 Last look · 11 What went wrong and why · 12 Money

`W` below stands for `python3 SKILL/scripts/window_tools.py`.

---

## 0. The bar, and one standard for each kind of thing

**The bar: good from far AND good from near, everywhere.** Measure yourself against finished games in which both hold, for example Witchbrook and Habbo: from far the place is one picture, from near every small thing is drawn with care and belongs to the same world. A place that is lovely as a whole and muddy, stuck together or mixed in style at 4x is **not finished**, however good the overview looks. (Look at such games and measure them; their pictures are not sent to the painter.)

Three looks before anything is shown. One "no" is enough to go back:

| Look | Ask |
| --- | --- |
| **Far**, the whole place | Does it read as one place? Does one thing jump out by its style? |
| **Play size**, one phone screen | Do neighbours look like the work of one hand? |
| **Near**, every tile at 4x | Is every leaf, slat and stone clear? Would this piece stand beside the best one you have? |

Judge with the eye first. A number (sharpness, lone squares) can pass while the thing is ugly.

**One kind of thing, one standard.** Every window is a new painting, and the painter invents its hedge anew each time. We found four hedges, four clipped bushes, three pavings and two bench angles in one park, each fine alone. So:

1. **List the kinds** in the place before the first order: hedge, bench, paving, edging, wall, shadow, rose, wood.
2. **One master piece for each**, chosen by the owner of the game from pieces side by side at 4x.
3. **Write its card:** height and width, angle, size of the smallest part counted in squares ("leaves 2 to 3 squares"), its tones as colour values from dark to light, its outline, its shadow.
4. **No order without a card** for every kind in the window. The master stands in the window or on picture 2, *and* the card stands in the words. A neighbour in the window alone is not enough: the painter took over the greens and still made the leaves twice as large.
5. **After every picture put all pieces of that kind in one row** at 4x. Whoever can tell which is the new one has found a fault.

**Five more rules, paid for with repeats:**

- **The input is flat, never a soft sketch.** A blurred draft comes back as a sharpened blur.
- **For plants the flat patch is an empty place, not a drawing.** Uneven edges, big uneven patches, and say so. Ruled edges come back as a green wall, one dot for each blossom as a string of pearls.
- **Everything with straight edges is measured before it is shown:** long edges fall 1 for every 2 sideways, on both axes.
- **A program never touches the look of a thing.** No drawing, mirroring, recolouring or smoothing. A weak piece is painted again in its place. And nothing is added that was not in the design somebody said yes to.
- **When something is taken away, look at what it was hiding.** A bed behind an old hedge ended in a straight cut.

(The cards were made late in the park, after the first round had failed the near look. From then on hedges, benches and arches held from far and near. That is why they come before anything large is painted now.)

---

## 1. Order of work

Eight steps. After the first five somebody else says yes (the owner of the game), and each yes is about something that is cheap to change *now* and dear later. Pictures are counted for a park of 1920 x 1200.

| | Step | What is shown | Done when | Pictures |
| --- | --- | --- | --- | --- |
| 1 | **Story.** Who comes here, what for, what has just happened? One main thing, three to five heights | three stories in words, each with a rough plan | one is chosen | 0 |
| 2 | **Grey version one can walk in.** Bare blocks at true scale; people walk, sit and stand behind things in it | the grey place, with a person walking | ways are two people wide, every seat is one somebody would choose (section 2) | 0 |
| 3 | **Design** of the whole place, painted over the grey version | up to three designs | one is chosen. What is not in it is not added later without asking. Then the grey version is changed to fit it, and walked again | 3 |
| 4 | **Standards.** One master piece and a card for each kind of thing that comes back: hedge, bench, paving, wall, tree, lamp. Made *after* the design, because it decides the materials | the masters in one row at 4x, beside a person | section 0 holds for each | 2 to 4 |
| 5 | **One corner to the very end:** ground, things, small things, in front and behind, lamps at night, one animal, in the game, on a real phone | the corner itself | it is good from far and near, by day and at night | 4 to 6 |
| 6 | **All the rest, one area at a time.** Every picture passes the gate below before it is set in. After each area **you check the whole of it yourself** (section 10) before you show it | finished areas, not single pictures | no area has an open finding | 40 to 75 |
| 7 | **Light and life:** sunset, night, water, wind, animals | the place in three lights, moving | section 9 | 0 |
| 8 | **Last look**, then into the game, closed to players until somebody opens it | the place in the game | sections 0 and 10 have no finding left | keep 10 |

Between two yeses go on by yourself.

**Why this order.** In our first two places the standards came after the ground, and hiding, seats and night came last. So hedges were painted three times, a road was too narrow after it was beautiful, and posts that people walked through were found when everything was done. Step 5 finds those faults on one corner instead of on a whole park. In the cafe the design came before the standards for the first time: a master chair made before anybody knows the style of the house may have to be made twice.

**Check before you show, not after.** We showed the hall of the cafe as soon as it was closed. The owner said "check the whole yourself first", and that look found ten faults in a place we had called finished: a railing with fields of different width, feet cut by the floor, a person behind a railing covered by the floor seen through it. Since then the look of section 10 is made after every area.

**The gate for every picture** (step 6). Two noes in a row: stop and look for the fault in the order, not in the painter.

1. `W grid`: the right grid, or it is not used.
2. Beside the master of its kind, both at 4 to 6x: would you know which one is new?
3. Long edges fall 1 for every 2 sideways.
4. A person beside it: is the size right?
5. Set in: nothing cut off, no seam, nothing left over from what stood there before.

The grey version stays **bare**. One full of furniture boxes ties the painter's hands, and the result looks like boxes.

**One list of things.** Keep one file with every thing in the place: kind, place, size, floor, does it hide people, can one sit on it, does it shine at night. Blocks, depth, walk map, seats and lamps should all be made from it. We had five lists, and most of the late faults were two lists that said different things. (There is no ready tool for this yet.)

---

## 2. Space (before anything is painted)

1. **Size of the whole first**, house and outdoors together. A thin strip of garden looks cramped, a huge one looks empty. Here: garden about 1.3 times the floor of the house.
2. **Groups of two to five things** that belong together, open floor between them. Rich corners, a calm middle. Nothing is put somewhere "to fill a gap".
3. **How full?** Share of the picture with busy detail about 25 to 37 %. Above half it feels stuffed, near 20 % nobody designed it.
4. **Ways:** 1.4 m wide everywhere (two people side by side), 0.7 m only directly at a seat. Chairs, pots, lamps and trunks count as obstacles.
5. **Seats somebody would really choose:** back to a wall, bed or hedge, at least 3 m of view in front, 45 cm for the legs, never the face to a wall. That a seat can be *reached* is not enough.
6. **A door sits in the wall**, its front level with the outer face of the wall. What stands nearer to us (a pier) covers the post behind it.
7. **Everything square stands with a corner towards us** (its top is a 2:1 diamond), also flower tubs and crates.
8. **Sizes against each other:** a garden arbour is smaller than a tree, a wheel of a bicycle reaches 40 % of a person. True metres are not enough beside figures with big heads: `W beside --picture scene.png --figure person.png --at X,Y --out look.png`, for every single thing.

---

## 3. The pictures you send

**One window is always 384 x 216 art pixels, enlarged 7 times** (2688 x 1512, ordered as 16:9, 2K).

```bash
W card --picture flat.png --at 1062,640 --out R.png        # picture 1: the window
W grid R.png ref.png                                       # both must say "good"
#   order picture 1 = R.png, picture 2 = ref.png, words    -> R_answer.webp   (ask for PNG or lossless WebP, never JPEG)
W grid R_answer.webp                                       # good, or do not use it
W back --answer R_answer.webp --out R_1x.png               # judge THIS one, never the big answer
```

**The most expensive lesson:** the example picture (picture 2) must have pixels of the same size as picture 1. We sent a small detail enlarged 21 times; the model painted on *its* squares, and six pictures came back with squares half as large again, or too small. Brought to the grid they had pixels of two sizes and soft edges, and they were already built in before we measured. So picture 2 has the size of a whole window as well: single finished pieces of your own place on flat magenta, all at the same 7 times. After that, 14 of 14 were on the right grid at the first try.

![left: painted on another grid, brought to ours; right: on the right grid](../samples/game/wrong_grid_right_grid.webp)

More rules for the pictures:
- **What is wanted must look unfinished**: plain flat colour. A full picture that shall only be "polished" comes back unchanged (3 to 9 % of the pixels).
- **What is finished stays in the window** as an anchor and is named as such: "everything in it stays exactly as it is, pixel for pixel, except …".
- **The example shows only what is wanted.** Walls in the example grow in your lawn, books in the example come back three times.
- A window of half the size enlarged twice as much comes back painted twice as fine: mud.
- **Picture 2 holds small parts, never a whole thing.** Whatever is complete in it is copied one to one, often at the very same spot. We sent a finished corner of a deck as a measure for the wood, and a second deck stood in the open sea. A whole roof window, a whole tree and a whole rock came back the same way. Send one field of a railing, one cloud of leaves, a short piece of beam with one post. Say "only for the hand of the wood".
- **Never the neighbouring stretch and never the soft design sketch in picture 2.** The neighbour's front is painted again at the neighbour's height; the sketch is copied with its blur. The design is told in words and in flat shapes.
- **The best place for a standard is inside picture 1.** A small finished tree standing beside the flat crown gave the same hand at once, after two tries with the tree in picture 2 had failed.
- **Flat light shapes are copied as they are.** Two tones in a crown come back as icing on a cake. One tone, and the light in words.
- **Say what is NOT there** when the answer could invent something: "behind this edge there is only open sea, no second platform". What was not ordered is not taken over, however pretty: a third house, a second deck and a twin rock stayed out.
- **Say in words** how large the parts are, counted in squares, and what is unclear ("the brown field behind the column is floor").

The block of words that goes at the end of every order:

> Light from the upper left. Outline exactly one square wide, a dark tone of the thing's own colour, never black; a line between two things belongs to the one in front. No half squares, no blur, no gradients, no dithering, no checkerboard, no lonely single squares, no noise. No people, no letters, no frame.
> THE GRID, most important: both images are 384 squares wide and 216 high, every square has the same size in both. The answer has exactly this same grid, every square as big as the squares in image 1, not bigger and not smaller.

---

## 4. The ground, in waves

1. Lay **all** ground back to one flat colour per material: floor, tiles, lawn, path, paving. What the design needs is already in it: the inlay round the tree, the path as a band, beds as brown fields with an edge.
2. Cover the place with windows that overlap by 60 pixels or more.
3. **Wave 1:** only windows that do not touch each other. **Wave 2:** their neighbours, which now see the finished ones in the overlap. And so on. Never two windows that touch in one wave.
4. Take over only the material that was asked for, and only where nothing is finished yet. Leaves and grass that grow over an edge come along.
5. **Patterns are laid out board by board, not described.** "Each board runs along the ground, never level" in words gave boards standing upright, twice. With every board drawn into the flat floor, 92 to 100 % of the joints came back on their own square, and floors of five windows met without a seam:
   ```bash
   W boards --picture flat.png --mask floor.png --pattern herringbone --at 880,103 --out laid.png     # or: rising, falling
   ```
   Keep `--at` the same for all windows of one floor. In the words: "picture 1 already shows where every board lies, keep it, only give it the finished hand". A pattern that is already finished in the window runs on by itself. Where the tone differs a little, match the median per material in the overlap; where it differs much (grey boards beside brown ones), order it again with the finished boards in the window.
6. **Railings and fences the same way:** every post, rail and ring as a flat line, one width for all fields, and a whole number of fields in each run. Painted window by window without this, one field had two rings and the next was a third wider.
7. **A floor that lies lower than the ground before it cannot be told by flat colour.** The painter makes steps up of it. Paint what is behind first, then the edge; or ask whether the step is needed at all.
8. **Calm water needs hardly any pictures.** Paint the sea along the shore, the walls and the piles. The open water between is one tone of that same sea, with finished ripples moved there by whole squares, far apart. That closed about nine windows of sea for nothing.
9. Sun patches, the shade below a gallery and under trees are multiplied **after** painting.

**Flower beds are ground, not things.** Flowers cut from somewhere and laid on the lawn always look cut out. Draw the bed as a brown shape with an edge and have it planted: groups of one kind that flow into each other, low at the edge and high at the back, grass against the stones. A tree gets a ring of low flowers.

![sent, answered, set in](../samples/game/sent_answer_placed.webp)

---

## 5. Things of their own

Chairs, tables, stairs, railings, lamps, trees, a porch: everything that hides people or is sat on.

1. A **measuring block** on flat magenta (`#FF00FF`) at exact place, size and angle in a 384 x 216 window, 2 to 8 things on it. Picture 2 as in section 3.
2. The block gives **size, place and angle, not the design.** The words describe the design. **A fault in the block comes back in the painting:** our boats had a seat that stuck out over the side in the block, and so had all the painted ones. Look at the blocks at 4x before you order.
3. Old blocks with new words give a new design that fits at once: seats and ways keep working.
4. Cut it off the magenta by colour distance. Things with purple or pink flowers lose them with an ordinary key: measure the distance to pure magenta, then replace pink rims with the thing's own dark tone.
5. **The structure must be readable first, the plant second.** An arbour with leaves over the whole roof is a tree. One third is enough.

**Long thin things look like a saw.** Slats, rails and steps at 2:1 with a hard dark line beside a hard light line are the reason. Cure: members four to five pixels thick with three tones, round ends, an outline only outside, inner joints one tone darker and interrupted, no gaps to look through between the steps.

---

## 6. Small things

Books, cups, tools and flowers decide how rich the place feels from near. Paint them **inside the finished scene**: empty the shelf or table to flat colour, then let the window be filled.

1. **Few and big.** A book is 4 to 6 pixels wide, three to five in a group, then a gap. A blossom 6 to 11 pixels, with petals and a middle.
2. **A closed outline** of one pixel.
3. **Three or four tones and one bright spark.**
4. **Strong light against dark** inside the thing.
5. **Mixed kinds:** a plant, a box, a plate between the books.
6. **One little story:** the leaning book, the open drawer, the blanket over the chair.
7. **Never the same order twice.**
8. A thing that must be recognised (a newspaper) gets a small block with its few big parts, and the words "nothing smaller than this".

---

## 7. Taking it over

```bash
W take --scene flat.png --at 1062,640 --answer R_answer.webp --mask bed_mask.png --out new.png --layer bed.png
```

The mask is white where something may change, as large as the scene. Outside nothing changes. Give the picture that was *sent* as `--scene`: what differs from it is new. `--layer` saves the new part alone, for things that hide people.

`take` warns when the painted thing goes on outside of the mask. Believe it: a mask four rows too low cut the lid off a box, and nobody saw it for two hours. Look at every take-over at 9x beside the answer.

**Two things a program may do with painted squares:** move them by whole squares, and leave them out. That mends most seams without a new picture:
- **A stretch that sits a few squares off** is moved by whole squares until posts and courses meet. Measure the shift on a post, not by feeling.
- **A gap or something nobody ordered** is closed with finished boards, bricks or sand from beside it, moved *along their own line* (one down for every two sideways), so the joints run on.
- **One kind, one piece:** a red post among brown ones is replaced by the finished brown one.
- **Water and sand** of two windows never end in one straight line. Let the darker streaks run out row by row.
- **Too much of the same** (record sleeves, books) is cured by letting finished ones change places.

---

## 8. Rules of drawing

| | |
| --- | --- |
| **Outline** | one pixel, a dark tone of the thing's **own** colour, about half to two thirds as light: leaves dark green, stone warm brown, steel slate blue. One rule for all, not one colour for all. People keep one dark line, so they stand out |
| **Line between two things** | belongs to the one in front |
| **Tones** | three or four per material, joints one tone darker |
| **Large faces** | never empty and never full: long boards, few joints, one knot |
| **Objects are never drawn by a program.** | A program makes blocks, masks, depth and the light of the whole picture; it does not mirror, recolour or smooth a thing |
| **Numbers** | `back` prints them. Squares with two colours: up to 6 % good, above 20 % paint again. Lone squares: up to 8 % good, flowers up to 12 % |

---

## 9. In front, behind, seats, night

- **Depth for every pixel** instead of layers: `s = u + v` of the ground below the thing (u and v are the two ground axes). A person at `s_p` is hidden by every pixel with a larger `s`. Whatever is drawn last must still ask the depth.
- A thing that people stand *in* (a ring bed with a fountain, a chair) is split: back half, person or fountain, front half.
- **Sitting:** the seat never covers the person. Chair towards us: chair, then person. Chair away from us: seat, person, back rest.
- **Shadows:** round things a round one, square things a diamond, directly under the thing. Nothing floats.
- **Seat with its back to us:** the person sits *behind* the back rest. Put their own depth behind it, or they sit on the outside of the chair.
- **Everything one can walk behind needs its front.** Make a list of kinds and tick them off: posts, ropes, railings, fences, hedges, single trees at the edge, lanterns, arches, bicycles, low walls. In our park six of eleven rope posts and a whole row of trees had none, and nobody saw it in the picture.
- **Gaps stay open:** you see a person through a railing, a rope or a crown. A fence with filled gaps is a board. Only the iron itself gets the depth of the railing; the floor one sees *through* it keeps the depth of the floor, or people behind it lose their legs.
- **Nobody sits straight behind a pole** or under a roof edge that covers the face. Every seat gets its own picture with a person on it; "reached" and "drawn in the right order" are not enough.
- **Then let the program look:** `python3 SKILL/scripts/scene_tools.py audit --picture day.png --depth depth.npy --walk walk.npz --person figure.png --out audit.png` puts a person on every place. Pink are crumbs: somebody shines through a hole of one square, or a lone square of leaf hangs on their face. Blue are places where they disappear. Pink along railings and in crowns is right, everywhere else it is a fault.
- **Sunset and night:** `scene_tools.py light --mood night --picture day.png --lamps lamps.json --lit glass.png --sheet 28,39,64 --out night.png` (and `--mood sunset`). Cooler and darker, rings of warm light at every lamp, the glass of the lamps bright. Equal squares stay equal, so nothing gets soft. Then look for what the day left behind: the shadow of the sun under a roof, sky between branches that stayed light, a thing on the border that got two lights.
- **A lit house at night has two lights:** the lamps inside end at its walls and its open side, the glass shows the evening outside, and no lamp lays a pale ring on open water. Make the picture once with the inner lamps and once with the outer ones, and put them together along the walls.

![the same corner in the morning, at sunset and at night](../samples/game/three_lights.webp)

- **Movement** (`movement.md`): water glides sideways in its own rows, a fall runs down in its own columns, single petals, a few animals with somewhere to go. Animals follow points on open ground and turn round before things, unless their depth is asked as well. Everything is a function of one clock, so all players see the same.
- **Then a page to walk in**, before the game (this kit has no ready page for Road 3; how walking, seats and depth work is in `walkable.md`): sit a person on every seat and put all pictures on one sheet, walk 150 random ways, tap like a finger. That found three faults no picture had shown.
- **When a picture changes a height, the walk map, the depth and the seats change in the same step.** We painted a hall and its terrace level, and the walk map still climbed a metre there: the owner felt steps nobody could see. "Everything can be reached" does not find this. Walk once over every place where two floors meet and write down height and speed on the screen for each picture of the walk: on level ground both stay the same.

---

## 10. The last look

Cut the place into tiles, enlarge each 4 times, and look at one after the other. Ask at every thing:

1. **Is it cut?** Feet, roots, lids, a straight edge where none belongs.
2. **Who is in front of whom?** Posts and walls, crowns and shelves, pots and wall tops.
3. **How large is it beside a person?**
4. Does it stand on our diamond grid, or flat from the side?
5. Does it have a shadow, and does the shadow have its shape?
6. Do floors meet without a strip that looks like a wall? Broken dark lines at joints?
7. Corners in paths, seams in the lawn?
8. The same thing twice side by side?
9. Does every railing, floor and post keep one measure and one colour from end to end?
10. Beside the chosen design: what is missing, what is there that nobody chose? Say both when you show it.
11. All of it again at night.

The first three are the ones the maker overlooks and the owner sees at once.

---

## 11. What went wrong and why

| What we saw | Cause | Now |
| --- | --- | --- |
| Good from far, mud from near | whole picture painted at once | windows of 384 x 216 |
| Things look like coloured boxes | the grey model was too finished, the model copied it | bare greybox, blocks only for size |
| Rich things on a poor ground | things painted singly, ground by program | ground painted as one |
| Small shelf ugly beside a lovely tree | details finer than one pixel | rules of section 6, painted in place |
| Pixels of two sizes | example picture with larger squares | `grid` before and after every order |
| "Too crowded", then "too empty" | things placed before the space was measured | section 2 |
| Chairs nobody could sit on | only reachability was tested | seat rules, a person on every seat |
| Arbour larger than the trees | the order asked for "the whole roof" | size against neighbours, structure first |
| Flowers like stickers | cut and laid down | beds planted in the scene |
| The same hedge in four styles | every window invented its own | one standard for each kind, section 0 |
| Hedges, arches and benches painted three times | standards came after the ground | step 4 |
| People walked through posts, ropes, single trees | fronts were made last, from memory | list of kinds, `audit`, one corner to the end |
| A bag and a basket stood on after they were taken out | removed by day, not at night | after every change all lights are made anew |
| A swing and a bicycle were gone after a clean-up | a rule "looks like ground" was too wide | such rules only in named places, compare before and after |
| Sunset pink all over | colours learnt freely from another picture | few, fixed steps (`light`) |
| Good from far, blurred again from near | a soft sketch was sent to be "painted clearly" | flat input only |
| A second deck in the open sea, a third house, the same rock twice | a complete thing stood in picture 2 | small parts only, and say what is not there |
| Floor boards standing upright | the pattern was described in words | `boards`, laid out one by one |
| A railing with narrow and wide fields | every window had its own measure | posts and rings as flat lines, one width |
| Seats of a boat over its side | the fault stood in our block | look at the blocks at 4x |
| One jetty half brown, half grey | both halves ordered in one wave, each without the other | the second half after the first, with its boards in the window |
| Invisible steps under the feet | the picture was made level, the walk map was not | change both together, measure height and speed while walking |
| Ten faults after "finished" | shown before the whole was looked at | own check after every area |

---

## 12. Money

One picture is about US$0.025. Library: 85 pictures. Park: 152, a good part of them second and third tries. Cafe, made in the order of section 1: 56 (3 designs, 3 sheets of standards, 9 for the first corner, 41 for the rest), about nine of them second tries or repairs; 59 had been agreed for the rest alone. For a place of about 1900 x 1100 count on 60 to 95, more where there is much planting, less where there is much sea; hold back ten for the last look. A window of ground, a block with several things, a bed: one picture each. Say the number and the sum before you order, and wait for a yes. One answer per order; a weak one is looked at and understood before it is ordered again. Most of our repeats were our own mistakes in the order, not the model's.
