# Scroll wheel for keyboards

Parametric mouse-style scroll wheel for custom keyboards, by Ciaanh. This is a fork of
[THQWGD001 by Taro Hayashi](https://github.com/Taro-Hayashi/THQWGD001), whose original files and
documentation are kept below. It adds wider wheels with a smaller diameter and is not tied to one keyboard.

> **Prototype:** the parts of this fork have not been printed or tested yet.

![Widths 6, 8, 10 and 12 mm, with O-rings (back) and ribs (front)](img/scroll_wheel_variants.jpg)

## Choose a wheel

Diameter 16 mm (18 mm on the original). Both wheel styles fit the same housing.

| Rim width | Module length | O-rings | Footprint |
| --- | --- | --- | --- |
| 6 mm | 19.4 mm | 2 | Original `THQWGD001C` |
| 8 mm | 21.4 mm | 2 | `ScrollWheel_W8_4pin_1` or `_2` |
| 10 mm | 23.4 mm | 3 | `ScrollWheel_W10_4pin_1` or `_2` |
| 12 mm | 25.4 mm | 4 | `ScrollWheel_W12_4pin_1` or `_2` |

- **Module length** is measured along the axle, switch leads included. Allow 16 mm across the axle.
- **Direction:** rotate the footprint by 90 degrees to scroll front to back or left to right.
- **Footprint `_1` or `_2`:** encoder pins on the wheel side or on the outer side, as on the original.
- **O-rings:** 13 x 1.5 mm. Choose `wheel_ribbed` to do without them.

## Files

- `step/ScrollWheel/common/`: base, cover and spacer, the same for every width.
- `step/ScrollWheel/W<width>_D16/`: axle and both wheels.
- `KiCad/footprints/ScrollWheel.pretty/`: footprints. Use them with the original `THQWGD001_with_Click` symbol.
- `KiCad/3dmodels/ScrollWheel.3dshapes/`: 3D models. Set the KiCad path `SCROLL_WHEEL_DIR` to this repository.
- `parametric/`: the script that generates all of the above.

The encoder, switch, screws and [assembly guide](assemble_c.md) are those of the original.

## Make another size

```
pip install -r parametric/requirements.txt
python parametric/scroll_wheel.py --width 14 --diameter 18 --kicad
```

Widths from 6 to 20 mm and diameters from 16 to 20 mm are accepted. The O-ring inner diameter is the wheel
diameter minus 3 mm. The script stops with an error if the wheel collides with its housing.

## Changes from the original

- Wheel redrawn: 16 mm diameter, several widths, O-ring grooves or ribs. The bore is the original one.
- Base and cover thinned above the axle, so that the smaller wheel still stands out by 2 mm.
- Axle lengthened for the wide wheels, with the same sections and the same tip as the original
  (the 6 mm wheel uses the original axle unchanged); base, spacer, switch and screw holes moved accordingly.

## Next

- Other encoder heights than 11 mm.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), like the original. Credit both
[Taro Hayashi](https://github.com/Taro-Hayashi/THQWGD001) and Ciaanh when you reuse this fork.

---

# 1U Wheel Encoder THQWGD001 with Tatctile Button
([日本語（note）](https://note.com/taro_hayashi/n/nf608af2136d1))

![](img/test.jpg)

## Files
- https://github.com/Taro-Hayashi/THQWGD001/tree/main/step/THQWGD001C

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/Taro-Hayashi/THQWGD001">THQWGD001C</a> by <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://x.com/w_vwbw">Taro Hayashi</a> is licensed under <a href="https://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">CC BY 4.0<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1" alt=""><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1" alt=""></a></p>


## Required

![](img/contents_c.jpg)

||||
|-|-|-|
|Shaft|1|THQWGD001C_shaft.stp|
|Spacer|1|THQWGD001C_spacer.stp|
|Curve wheel|1|THQWGD001C_wheel_curve.stp|
|Flat wheel|1|THQWGD001C_wheel_flat.stp|
|Base|1|THQWGD001C_base.stp|
|Cover|1|THQWGD001C_cover.stp|
|[Wheel Encoder](https://ja.aliexpress.com/item/1005010195419235.html)|1|11mm|
|[Tactile Button](https://www.aliexpress.com/w/wholesale-B3F%2525252d1062.html)|1|6x6x7mm|
|M2 screws|2|5mm or 6mm|
|M2 nuts|2||


### Assemble guide

- https://github.com/Taro-Hayashi/THQWGD001/tree/main/assemble_c.md

![](img/overall.jpg)

## Footprints and Symbol

- https://github.com/Taro-Hayashi/THQWGD001/tree/main/KiCad/

![](img/footprint_c.jpg)

![](img/size_c.jpg)

# 1U Wheel Encoder THQWGD001

![](img/main.jpg)


## Files

- GitHub https://github.com/Taro-Hayashi/THQWGD001/tree/main/step/THQWGD001
- Printables https://www.printables.com/model/949835-1u-wheel-encoder-thqwgd001
- Maker World https://makerworld.com/en/models/550355#profileId-468693

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/Taro-Hayashi/THQWGD001">THQWGD001</a> by <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://x.com/w_vwbw">Taro Hayashi</a> is licensed under <a href="https://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">CC BY 4.0<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1" alt=""><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1" alt=""></a></p>



## Required

![](img/contents.jpg)

||||
|-|-|-|
|Curve wheel|1|THQWGD001_wheel_curve.stp|
|Flat wheel|1|THQWGD001_wheel_flat.stp|
|Shaft|1|THQWGD001_shaft.stp|
|Base|1|THQWGD001_base.stp|
|Cover|1|THQWGD001_cover.stp|
|[Wheel Encoder](https://www.aliexpress.com/item/1005005353854113.html)|1|11mm|
|M2 screws|2|5mm or 6mm|
|M2 nuts|2||

### Assemble guide
- https://github.com/Taro-Hayashi/THQWGD001/tree/main/assemble.md

## Footprints and Symbol
- https://github.com/Taro-Hayashi/THQWGD001/tree/main/KiCad/

![](img/footprint.jpg)

![](img/size.jpg)

# PCB Sample
- https://github.com/Taro-Hayashi/THQWGD001/tree/main/PCB_sample
  
![](img/sample.jpg)
![](img/usage.jpg)

# BOOTH
https://tarohayashi.booth.pm/items/5967252
