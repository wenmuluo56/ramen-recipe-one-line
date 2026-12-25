# Ramen line: candidate shortlist and decision

Contest: make.fun — **One-Line Recipe for the Perfect Bowl of Ramen** (`u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636`).

Brief and gate: one line, UTF-8, 1–200 characters, nonblank. The judge, in order, weighs (1) a complete recipe naming broth, noodles, tare/seasoning, toppings and one memorable trick; (2) cookability with concrete detail (how the broth is built, how long the noodles cook, what seasons the bowl); (3) a specific, surprising memorable trick; (4) a single sentence with no title, list or postscript; (5) no vague slogans or padding.

Character counts below are Python `len()` of the line including its final period and excluding its trailing newline. Every candidate is a single line and is at most 200 characters.

| # | Angle | Candidate line | Chars |
|---|---|---|---:|
| 01 | Caramelized miso | Toast 1 tbsp white miso in a dry pan until caramelized, add 2 cups chicken stock, 1 tsp soy, simmer 5 min, add fresh ramen noodles 2 min, top with a 6½-min egg, scallions, corn and 1 tsp chili crisp. | 199 |
| 02 | American cheese | Simmer 2 cups chicken stock with garlic, 1 tbsp white miso and 1 tsp soy 5 min; add fresh ramen noodles 2 min; top with a 6½-min egg, scallions and corn; stir in 1 slice American cheese until silky. | 198 |
| 03 | Peanut butter | Simmer 2 cups chicken stock with garlic, 1 tbsp white miso and 1 tsp soy for 5 min; add fresh ramen noodles 2 min; top with a 6½-min egg, scallions and corn; stir in 1 tbsp peanut butter until creamy. | 200 |
| 04 | Charred scallion | Char 4 scallion whites in a dry pot, add 2 cups chicken stock, 1 tbsp white miso, 1 tsp soy and garlic, simmer 5 min, add fresh ramen 2 min, top with a 6½-min egg and sliced scallion greens. | 190 |
| 05 | Tomato + frozen butter | Simmer 1 halved tomato, 2 cups chicken stock, 1 tbsp white miso and garlic 8 min; add fresh ramen 2 min; top with a 6½-min egg, scallions and corn; grate 1 tsp frozen butter over the hot broth. | 193 |
| 06 | Brown butter | Simmer 2 cups chicken stock, 1 tbsp white miso, 1 tsp soy and garlic 5 min; cook fresh ramen noodles for 2 min; top with a 6½-min egg, scallions and crisp nori; finish with 1 tsp nutty brown butter. | 198 |
| 07 | Miso butter corn | Simmer 2 cups chicken stock with 1 tbsp white miso, 1 tsp soy and garlic for 5 min; add fresh ramen noodles 2 min; top with a 6½-min egg, scallions, corn and 1 tbsp butter; stir until melted. | 191 |
| 08 | Silky yolk | Whisk 1 tbsp white miso and 1 tsp soy into 2 cups hot chicken stock, add fresh ramen noodles 2 min, top with scallions and corn, then whisk a raw egg yolk into the hot broth for a silky finish. | 193 |
| 09 | Instant coffee | Simmer 2 cups chicken stock with 1 tsp instant coffee, 1 tbsp white miso, 1 tsp soy and garlic for 5 min; add fresh ramen 2 min; top with a 6½-min egg and scallions; finish with chili oil. | 188 |
| 10 | Gochujang | Simmer 2 cups chicken stock with 1 tbsp gochujang, 1 tsp soy and garlic for 5 min; add fresh ramen noodles 2 min; top with a 6½-min egg, scallions and corn; finish with 1 tsp toasted sesame oil. | 194 |
| 11 | Mayonnaise | Simmer 2 cups chicken stock with 1 tbsp white miso, 1 tsp soy and garlic for 5 min; add fresh ramen 2 min; top with a 6½-min egg, scallions and corn; stir in 1 tsp mayonnaise for extra silk. | 190 |
| 12 | Black garlic oil | Simmer 2 cups chicken stock with 1 tbsp white miso and 1 tsp soy 5 min; add fresh ramen 2 min; top with a 6½-min egg, scallions and corn; finish with 1 tsp garlic fried black in sesame oil. | 189 |

## Pair comparison against the brief

All twelve pass the gate and name all five required parts, so the ordered criteria decide the ties. Applying the judge's first-difference rule gives this bracket (winner listed first):

**Play-in**
- **12 Black garlic oil** over 09 Instant coffee: both are cookable; the black-garlic finish is a defined, appetising trick, while coffee reads as a gimmick rather than a better bowl.
- **08 Silky yolk** over 11 Mayonnaise: a whisked raw yolk is a real technique with a named result; mayonnaise is the more generic richness hack.
- **07 Miso butter corn** over 10 Gochujang: the melting butter is the more tactile remembered detail; gochujang mostly reads as a extra seasoning, not a trick.
- **06 Brown butter** over 03 Peanut butter: nutty brown butter is a deliberate, aromatic technique; peanut butter is the more familiar hack, and 03 uses the whole 200-character budget.

**Quarter-finals**
- **01 Caramelized miso** over 12 Black garlic oil: dry-toasting the miso itself is the more unexpected move; 01 also measures the chili-crisp topping.
- **02 American cheese** over 08 Silky yolk: the cheese melt is the more surprising bowl-specific trick, and 02 lists a fuller topping set.
- **04 Charred scallion** over 07 Miso butter corn: charring the whites, then slicing the greens on top, is a two-for-one trick; butter-and-corn is the more familiar Sapporo formula.
- **05 Tomato + frozen butter** over 06 Brown butter: the halved tomato builds the broth for 8 min and the frozen butter grating is the fresher, more surprising detail.

**Semi-finals**
- **01 Caramelized miso** over 02 American cheese: both are complete and cookable; at the trick criterion, dry-pan caramelized miso is the more distinctive cook's technique and reads as a “perfect bowl” trick rather than a processed-cheese shortcut.
- **04 Charred scallion** over 05 Tomato + frozen butter: 04 reuses the scallion as both broth base and topping and gives an explicit drying/charring step; 05 leaves the tomato half without an instruction to break it down.

**Final**
- **01 Caramelized miso** over 04 Charred scallion: both name all five parts. 01 gives a clear visual doneness cue (`until caramelized`), both cook times (`simmer 5 min`, `noodles 2 min`), measured seasoning and four toppings including `1 tsp chili crisp`; its dry-pan miso trick is specific and surprising. This is the strongest line against the ordered brief.

## Final pick

`01 Caramelized miso` — **199 characters** (200 UTF-8 bytes; 200 characters including the one trailing newline).

> Toast 1 tbsp white miso in a dry pan until caramelized, add 2 cups chicken stock, 1 tsp soy, simmer 5 min, add fresh ramen noodles 2 min, top with a 6½-min egg, scallions, corn and 1 tsp chili crisp.

The first draft was the 02 American-cheese line; it was replaced via `tools.edit` with this toasted-miso line, after which validation was added via a second `tools.edit`.
