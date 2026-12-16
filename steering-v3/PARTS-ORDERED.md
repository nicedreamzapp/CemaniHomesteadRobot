> [!WARNING]
> **Still in the build phase. Please don't build from this yet.**
> I haven't built or tested this steering on the real robot yet. These files are my working design, and parts of it may change once I put it together. I don't recommend anyone build or use it until you've completely thought it through yourself, or wait for me to build it first and post how it went.

# Front steering v3: what is ordered (2026-11-18)

Front axle only (2 corners + 1 tie rod + 1 actuator). The rear axle for 4-wheel steering comes later as an identical copy.
Design: `../steering-v3-view/corner-cart.html` (corner view), `FIT_CHECK.md`, `PARTS-FRONT.md`, `../steering-v3-view/buy-list.html`.

Status key: **ORDERED** = order confirmation on file. **BOUGHT (no conf.)** = bought per Matt 11/18, confirmation not on file yet. **ON HOLD** = not ordered on purpose.

## Pololu (ORDERED 11/18/2026, Pololu sales order 1J606749, SHIPPED 11/18)
| Qty | Part | Part number | Price | Status |
|---|---|---|---|---|
| 1 | Glideforce LACT4P-12V-10 linear actuator, 4 in stroke, pot feedback, 246-346 mm hole to hole | Pololu 3645 | $194.88 | ORDERED |
| 1 | Glideforce light-duty mounting bracket (back pin, on the 2020 stub under the left side rail) | Pololu 2314 | $24.07 | ORDERED |

Only one bracket: the rod end bolts straight to the right steering plate.

## eBay ($19.98, BOUGHT (no conf.))
| Qty | Part | Part number | Price | Status |
|---|---|---|---|---|
| 2 | UCF204-12 flange bearing, 3/4 in bore (one per front corner, under the side rail + inboard rail) | eBay 170523091215 (Carnell Sales) | $9.99 each | BOUGHT (no conf.) |

## Zoro (about $37.07, ORDERED 11/18/2026, Zoro order WB5666745153)
| Qty | Part | Part number | Price | Status |
|---|---|---|---|---|
| 2 | Ruland face-mount clamp collar, 3/4 in bore, 40 OD x 15 wide, 2 tapped M6 face holes | Ruland FHT-MCL-12E-F, Zoro G708673879 | $25.58 | BACKORDERED, Zoro est. ship 12/3/2026 (email 11/19) |
| 2 | Clevis pin 3/4 x 2 in, steel (the kingpin) | Zoro G3393796 | $9.50 | ORDERED |
| 1 | M5 nylock nuts, stainless, 50 pack | Zoro | $1.99 | ORDERED |

## Amazon (14 items, $140.16, BOUGHT (no conf.))
| Qty | Part (what it does) | Part number | Price | Status |
|---|---|---|---|---|
| 20 pk | M5 x 18 socket head, stainless (bearing to frame, 4 per corner) | B019ETH1CC | $9.69 | BOUGHT (no conf.) |
| 1 kit | M5 drop-in T-nuts for 2020 | B0DMCS8KW4 | $12.99 | BOUGHT (no conf.) |
| 100 pk | M5 washers, 15 mm (fender size) | B0DDH3QNH4 | $7.69 | BOUGHT (no conf.) |
| 10 pk | Sleeves 12 OD x 5.2 ID x 10 (fill the bearing's bigger bolt holes) | B0BYT4HFFZ | $13.19 | BOUGHT (no conf.) |
| 10 + 20 | uxcell standoffs 10 mm + 5 mm, M5 (stacked = 15 mm, 4 per corner, black plate to steering plate) | 2 listings, see buy-list.html | $11.78 | BOUGHT (no conf.) |
| 1 pk | M5 x 40 socket head (black plate + standoff + steering plate, fender washer + nylock on top) | B094HQMSQF | $9.99 | BOUGHT (no conf.) |
| 20 pk | M6 x 16 flat head (collar to steering plate, 2 per corner, countersunk) | B09Y5PLLGD | $7.99 | BOUGHT (no conf.) |
| 2 | CF5 heim joints, 5/16 bore, 5/16-24 RH female, jam nuts | B0C9Y6S5CP | $9.99 | BOUGHT (no conf.) |
| 1 | Tie rod 5/16-24 x 7.9 in (200 mm), arrives Nov 30 - Dec 4 | see buy-list.html | $7.89 | BOUGHT (no conf.) |
| 5 pk | Heim spacers 8.2 ID x 16 OD x 8 (one under each heim) | B0CBJGC6TK | $9.99 | BOUGHT (no conf.) |
| 1 kit | 5/16 x 1-1/2 bolts + nylocks, galvanized (heim joints to the steering plates) | B0CJQ3PWF5 | $21.99 | BOUGHT (no conf.) |
| 10 sets | 1/4-20 x 1-1/2 bolts + nylocks (actuator rod end to the right plate) | B081FDPMXS | $6.99 | BOUGHT (no conf.) |
| 1 | Fgruh M5 screw assortment (spare, optional) | see buy-list.html | $9.99 | BOUGHT (no conf.) |

## Steering plates (ON HOLD)
| Qty | Part | Source | Price | Status |
|---|---|---|---|---|
| 1 + 1 | Steering plates, 1/4 in 6061 aluminum, 98 x 167 mm, laser cut; the right one has the actuator hole | `../steering-v3-view/plates/steer-plate-left-fixA.dxf`, `steer-plate-right-fixA.dxf` | not quoted | ON HOLD until the cardboard template test (`../steering-v3-view/template/`) |

## Already owned (not bought for this)
- 2020 extrusion: 2 inboard rails (110.9 mm), 2 cross pieces (44 mm), 1 actuator stub (110 mm)
- 2020 L brackets (stub to the left side rail, inboard rails to the frame)
- The 2 front black plates with their shocks and hub motor wheels (on the robot)
- Power and control electronics already on the robot; the Teensy 4.1 does actuator position control from the actuator's pot

## Totals
Pololu $218.95 + eBay $19.98 + Zoro about $37.07 + Amazon $140.16 = about $416 before tax, plates not included.

## Added 11/30 (fit-check fixes, NOT bought yet)
| Qty | Part | Where | Price | Status |
|---|---|---|---|---|
| 100 pk | 5/16 flat washers, stainless (2 mm, one under each heim instead of the 8 mm spacer) | https://www.walmart.com/ip/744166409 | $6.99 | TO BUY |
| 10 sets | 1/4-20 x 2 in bolts + nuts + washers (actuator rod end on its 8 mm spacer) | https://www.walmart.com/ip/17549774503 | $14.84 | TO BUY |
The 8 mm heim spacers (already owned) move under the actuator rod ends; the bracket spacer is a 5 mm standoff + fender washers (owned).
