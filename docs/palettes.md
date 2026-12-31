# Birds of the Americas

Use the FP ID, scientific name or common name to select a palette. The seven swatches run from low to high. A separate dot marks the accent color. Each table includes the full Python keys. Use `pp.names("FP076")` to list the names that select Barranquero andino. Capitalization and accents are optional. Use `pp.search("Flamenco")` to compare birds that share a name. Use `pp.catalog()` for the full list.

[Back to PlumaPlot](../README.md) · [Name sources and illustration credits](../NOTICE.md)

## Find a palette on the wheel

[Interactive wheel](https://yeehawadvisory.github.io/plumaplot/#FP076) · [Full size (light)](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel.png) · [Full size (dark)](https://raw.githubusercontent.com/yeehawadvisory/plumaplot/main/docs/wheel-dark.png) · [Clockwise index](wheel.csv)

Each spoke shows one palette, from dark at the center to light at the edge. The rim repeats the swatch with the highest chroma in OKLCH. Starting at twelve o’clock, the spokes follow the hue of that swatch clockwise. Each palette takes the same amount of space, so an angle on the wheel does not measure a color difference.

Select a spoke or its ID to see the bird, seven colors and Python code. [Barranquero andino](https://yeehawadvisory.github.io/plumaplot/#FP076) is `FP076` at position 111. [Hooded Grebe](https://yeehawadvisory.github.io/plumaplot/#FP150) is `FP150` at position 32. The [index](wheel.csv) numbers spokes and bands from one.

<details>
<summary>Rebuild the wheel</summary>

From the root of a [Git checkout](https://github.com/yeehawadvisory/plumaplot), rebuild the [index](wheel.py) and [interactive catalog](https://yeehawadvisory.github.io/plumaplot/palettes.json) from the [color records](../plumaplot/colors.json).

```sh
python docs/wheel.py
python docs/explorer.py
```

The [image exporter](https://github.com/yeehawadvisory/plumaplot/blob/main/docs/export-wheel.cjs) uses the same page in light and dark mode. It needs Node.js, Chrome and an internet connection for the Pluma illustration.

```sh
npm install --no-save --package-lock=false playwright-core
node docs/export-wheel.cjs
```

</details>

## FP001 to FP015

![Seven colors and highlight from Rufous Hummingbird through Blue Jay](plate-01.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP001 | Rufous Hummingbird | Colibrí rufo | *Selasphorus rufus* | `rufous_hummingbird` |
| FP002 | Anna's Hummingbird | Colibrí de Anna | *Calypte anna* | `annas_hummingbird` |
| FP003 | Bald Eagle | Águila calva | *Haliaeetus leucocephalus* | `bald_eagle` |
| FP004 | Canada Jay | Arrendajo canadiense | *Perisoreus canadensis* | `canada_jay` |
| FP005 | Varied Thrush | Mirlo cinchado | *Ixoreus naevius* | `varied_thrush` |
| FP006 | Steller's Jay | Chara copetona | *Cyanocitta stelleri* | `stellers_jay` |
| FP007 | Spruce Grouse | Gallo canadiense | *Canachites canadensis* | `spruce_grouse` |
| FP008 | Ruffed Grouse | Grévol engolado | *Bonasa umbellus* | `ruffed_grouse` |
| FP009 | Black-capped Chickadee | Carbonero cabecinegro | *Poecile atricapillus* | `black_capped_chickadee` |
| FP010 | Black-backed Woodpecker | Carpintero de lomo negro | *Picoides arcticus* | `black_backed_woodpecker` |
| FP011 | Northern Flicker | Carpintero de pechera común | *Colaptes auratus* | `northern_flicker` |
| FP012 | Pileated Woodpecker | Carpintero pileado | *Dryocopus pileatus* | `pileated_woodpecker` |
| FP013 | Eastern Bluebird | Azulejo garganta canela | *Sialia sialis* | `eastern_bluebird` |
| FP014 | Mountain Bluebird | Azulejo pálido | *Sialia currucoides* | `mountain_bluebird` |
| FP015 | Blue Jay | Arrendajo azul | *Cyanocitta cristata* | `blue_jay` |

## FP016 to FP030

![Seven colors and highlight from Ruby-throated Hummingbird through Baltimore Oriole](plate-02.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP016 | Ruby-throated Hummingbird | Colibrí gorjirrubí | *Archilochus colubris* | `ruby_throated_hummingbird` |
| FP017 | Black-chinned Hummingbird | Colibrí barba negra | *Archilochus alexandri* | `black_chinned_hummingbird` |
| FP018 | Northern Cardinal | Cardenal rojo | *Cardinalis cardinalis* | `northern_cardinal` |
| FP019 | Painted Bunting | Azulillo sietecolores | *Passerina ciris* | `painted_bunting` |
| FP020 | Indigo Bunting | Azulillo índigo | *Passerina cyanea* | `indigo_bunting` |
| FP021 | Lazuli Bunting | Azulillo lapislázuli | *Passerina amoena* | `lazuli_bunting` |
| FP022 | Scissor-tailed Flycatcher | Tijereta rosada | *Tyrannus forficatus* | `scissor_tailed_flycatcher` |
| FP023 | Greater Roadrunner | Correcaminos norteño | *Geococcyx californianus* | `greater_roadrunner` |
| FP024 | Green Jay | Chara verde | *Cyanocorax yncas* | `green_jay` |
| FP025 | Golden-cheeked Warbler | Reinita caridorada | *Setophaga chrysoparia* | `golden_cheeked_warbler` |
| FP026 | Black-capped Vireo | Vireo gorra negra | *Vireo atricapilla* | `black_capped_vireo` |
| FP027 | Crested Caracara | Caracara crestado | *Caracara plancus* | `crested_caracara` |
| FP028 | Red-winged Blackbird | Tordo sargento | *Agelaius phoeniceus* | `red_winged_blackbird` |
| FP029 | American Goldfinch | Jilguero norteamericano | *Spinus tristis* | `american_goldfinch` |
| FP030 | Baltimore Oriole | Turpial de Baltimore | *Icterus galbula* | `baltimore_oriole` |

## FP031 to FP045

![Seven colors and highlight from Western Meadowlark through Blue-throated Mountaingem](plate-03.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP031 | Western Meadowlark | Pradero del oeste | *Sturnella neglecta* | `western_meadowlark` |
| FP032 | Wood Duck | Pato arcoíris | *Aix sponsa* | `wood_duck` |
| FP033 | Wild Turkey | Pavo silvestre | *Meleagris gallopavo* | `wild_turkey` |
| FP034 | Roseate Spoonbill | Espátula rosada | *Platalea ajaja* | `roseate_spoonbill` |
| FP035 | Prothonotary Warbler | Reinita cabecidorada | *Protonotaria citrea* | `prothonotary_warbler` |
| FP036 | Calliope Hummingbird | Colibrí calíope | *Selasphorus calliope* | `calliope_hummingbird` |
| FP037 | Broad-tailed Hummingbird | Colibrí de cola ancha | *Selasphorus platycercus* | `broad_tailed_hummingbird` |
| FP038 | Costa's Hummingbird | Colibrí de Costa | *Calypte costae* | `costas_hummingbird` |
| FP039 | Allen's Hummingbird | Colibrí de Allen | *Selasphorus sasin* | `allens_hummingbird` |
| FP040 | Broad-billed Hummingbird | Colibrí de pico ancho | *Cynanthus latirostris* | `broad_billed_hummingbird` |
| FP041 | Violet-crowned Hummingbird | Colibrí de corona violeta | *Ramosomyia violiceps* | `violet_crowned_hummingbird` |
| FP042 | Berylline Hummingbird | Colibrí berilo | *Saucerottia beryllina* | `berylline_hummingbird` |
| FP043 | White-eared Hummingbird | Colibrí orejiblanco | *Basilinna leucotis* | `white_eared_hummingbird` |
| FP044 | Rivoli's Hummingbird | Colibrí magnífico | *Eugenes fulgens* | `rivolis_hummingbird` |
| FP045 | Blue-throated Mountaingem | Colibrí de garganta azul | *Lampornis clemenciae* | `blue_throated_mountaingem` |

## FP046 to FP060

![Seven colors and highlight from California Quail through Snowcap](plate-04.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP046 | California Quail | Codorniz californiana | *Callipepla californica* | `california_quail` |
| FP047 | Gambel's Quail | Codorniz de Gambel | *Callipepla gambelii* | `gambels_quail` |
| FP048 | California Condor | Cóndor californiano | *Gymnogyps californianus* | `california_condor` |
| FP049 | Acorn Woodpecker | Carpintero bellotero | *Melanerpes formicivorus* | `acorn_woodpecker` |
| FP050 | Elegant Trogon | Trogón elegante | *Trogon elegans* | `elegant_trogon` |
| FP051 | Painted Whitestart | Pavito aliblanco | *Myioborus pictus* | `painted_whitestart` |
| FP052 | Vermilion Flycatcher | Petirrojo | *Pyrocephalus rubinus* | `vermilion_flycatcher` |
| FP053 | Mexican Jay | Chara mexicana | *Aphelocoma wollweberi* | `mexican_jay` |
| FP054 | Western Tanager | Piranga carirroja | *Piranga ludoviciana* | `western_tanager` |
| FP055 | Red Warbler | Chipe rojo | *Cardellina rubra* | `red_warbler` |
| FP056 | Bee Hummingbird | Zunzuncito | *Mellisuga helenae* | `bee_hummingbird` |
| FP057 | Jamaican Mango | Mango jamaicano | *Anthracothorax mango* | `jamaican_mango` |
| FP058 | Red-billed Streamertail | Colibrí portacintas piquirrojo | *Trochilus polytmus* | `red_billed_streamertail` |
| FP059 | Violet Sabrewing | Fandanguero morado | *Campylopterus hemileucurus* | `violet_sabrewing` |
| FP060 | Snowcap | Colibrí copete de nieve | *Microchera albocoronata* | `snowcap` |

## FP061 to FP075

![Seven colors and highlight from Fiery-throated Hummingbird through Hispaniolan Trogon](plate-05.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP061 | Fiery-throated Hummingbird | Colibrí garganta de fuego | *Panterpe insignis* | `fiery_throated_hummingbird` |
| FP062 | Purple-throated Mountaingem | Colibrí montañés de garganta morada | *Lampornis calolaemus* | `purple_throated_mountaingem` |
| FP063 | Rufous-tailed Hummingbird | Amazilia colirrufa | *Amazilia tzacatl* | `rufous_tailed_hummingbird` |
| FP064 | Resplendent Quetzal | Quetzal resplandeciente | *Pharomachrus mocinno* | `resplendent_quetzal` |
| FP065 | Keel-billed Toucan | Tucán pico iris | *Ramphastos sulfuratus* | `keel_billed_toucan` |
| FP066 | Scarlet Macaw | Guacamaya bandera | *Ara macao* | `scarlet_macaw` |
| FP067 | Turquoise-browed Motmot | Guardabarranco | *Eumomota superciliosa* | `turquoise_browed_motmot` |
| FP068 | Montezuma Oropendola | Oropéndola de Moctezuma | *Psarocolius montezuma* | `montezuma_oropendola` |
| FP069 | Lovely Cotinga | Cotinga linda | *Cotinga amabilis* | `lovely_cotinga` |
| FP070 | Three-wattled Bellbird | Campanero de tres barbas | *Procnias tricarunculatus* | `three_wattled_bellbird` |
| FP071 | American Flamingo | Flamingo Americano | *Phoenicopterus ruber* | `american_flamingo` |
| FP072 | Cuban Tody | Cartacuba | *Todus multicolor* | `cuban_tody` |
| FP073 | Cuban Trogon | Tocororo | *Priotelus temnurus* | `cuban_trogon` |
| FP074 | Puerto Rican Tody | San Pedrito | *Todus mexicanus* | `puerto_rican_tody` |
| FP075 | Hispaniolan Trogon | Papagayo de La Española | *Priotelus roseigaster* | `hispaniolan_trogon` |

## FP076 to FP090

![Seven colors and highlight from Andean Motmot through Buffy Helmetcrest](plate-06.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP076 | Andean Motmot | Barranquero andino | *Momotus aequatorialis* | `andean_motmot` |
| FP077 | Steely-vented Hummingbird | Amazilia coliazul | *Saucerottia saucerottei* | `steely_vented_hummingbird` |
| FP078 | White-necked Jacobin | Colibrí nuquiblanco | *Florisuga mellivora* | `white_necked_jacobin` |
| FP079 | Sparkling Violetear | Colibrí chillón | *Colibri coruscans* | `sparkling_violetear` |
| FP080 | Green Hermit | Ermitaño verde | *Phaethornis guy* | `green_hermit` |
| FP081 | Buff-tailed Coronet | Colibrí colihabano | *Boissonneaua flavescens* | `buff_tailed_coronet` |
| FP082 | Collared Inca | Inca collarejo | *Coeligena torquata* | `collared_inca` |
| FP083 | Long-tailed Sylph | Cometa verdiazul | *Aglaiocercus kingii* | `long_tailed_sylph` |
| FP084 | Sword-billed Hummingbird | Colibrí picoespada | *Ensifera ensifera* | `sword_billed_hummingbird` |
| FP085 | Rainbow-bearded Thornbill | Picoespina arcoíris | *Chalcostigma herrani* | `rainbow_bearded_thornbill` |
| FP086 | Velvet-purple Coronet | Colibrí sietecolores | *Boissonneaua jardini* | `velvet_purple_coronet` |
| FP087 | Tourmaline Sunangel | Colibrí turmalina | *Heliangelus exortis* | `tourmaline_sunangel` |
| FP088 | Booted Racket-tail | Colibrí de raquetas | *Ocreatus underwoodii* | `booted_racket_tail` |
| FP089 | Indigo-capped Hummingbird | Amazilia frentiazul | *Saucerottia cyanifrons* | `indigo_capped_hummingbird` |
| FP090 | Buffy Helmetcrest | Chivito de páramo | *Oxypogon stuebelii* | `buffy_helmetcrest` |

## FP091 to FP105

![Seven colors and highlight from Santa Marta Woodstar through Amazonian Motmot](plate-07.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP091 | Santa Marta Woodstar | Rumbito de Santa Marta | *Chaetocercus astreans* | `santa_marta_woodstar` |
| FP092 | Multicolored Tanager | Tángara multicolor | *Chlorochrysa nitidissima* | `multicolored_tanager` |
| FP093 | Flame-rumped Tanager | Toche enjalmado | *Ramphocelus flammigerus* | `flame_rumped_tanager` |
| FP094 | Blue-gray Tanager | Azulejo común | *Thraupis episcopus* | `blue_gray_tanager` |
| FP095 | Golden Tanager | Tángara dorada | *Tangara arthus* | `golden_tanager` |
| FP096 | Golden-eared Tanager | Tángara orejidorada | *Tangara chrysotis* | `golden_eared_tanager` |
| FP097 | Andean Cock-of-the-rock | Gallito de roca andino | *Rupicola peruvianus* | `andean_cock_of_the_rock` |
| FP098 | Red-headed Barbet | Torito cabecirrojo | *Eubucco bourcierii* | `red_headed_barbet` |
| FP099 | Toucan Barbet | Compás | *Semnornis ramphastinus* | `toucan_barbet` |
| FP100 | Cauca Guan | Pava caucana | *Penelope perspicax* | `cauca_guan` |
| FP101 | Gold-ringed Tanager | Tángara del Tatamá | *Bangsia aureocincta* | `gold_ringed_tanager` |
| FP102 | Black-and-gold Tanager | Tángara aurinegra | *Bangsia melanochlamys* | `black_and_gold_tanager` |
| FP103 | Blue-winged Mountain Tanager | Tángara aliazul | *Anisognathus somptuosus* | `blue_winged_mountain_tanager` |
| FP104 | Southern Emerald Toucanet | Tucancito esmeralda | *Aulacorhynchus albivitta* | `southern_emerald_toucanet` |
| FP105 | Amazonian Motmot | Barranquero coronado | *Momotus momota* | `amazonian_motmot` |

## FP106 to FP120

![Seven colors and highlight from Blue-and-yellow Macaw through Hoatzin](plate-08.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP106 | Blue-and-yellow Macaw | Guacamaya azul y amarilla | *Ara ararauna* | `blue_and_yellow_macaw` |
| FP107 | Hyacinth Macaw | Guacamaya Azul | *Anodorhynchus hyacinthinus* | `hyacinth_macaw` |
| FP108 | Red-and-green Macaw | Guacamaya aliverde | *Ara chloropterus* | `red_and_green_macaw` |
| FP109 | Blue-throated Macaw | Paraba barba azul | *Ara glaucogularis* | `blue_throated_macaw` |
| FP110 | Toco Toucan | Tucán toco | *Ramphastos toco* | `toco_toucan` |
| FP111 | Channel-billed Toucan | Tucán Pechiblanco | *Ramphastos vitellinus* | `channel_billed_toucan` |
| FP112 | Guianan Cock-of-the-rock | Gallito de roca guayanés | *Rupicola rupicola* | `guianan_cock_of_the_rock` |
| FP113 | Spangled Cotinga | Cotinga celeste | *Cotinga cayana* | `spangled_cotinga` |
| FP114 | Pompadour Cotinga | Cotinga pompadour | *Xipholena punicea* | `pompadour_cotinga` |
| FP115 | Paradise Tanager | Tángara del paraíso | *Tangara chilensis* | `paradise_tanager` |
| FP116 | Seven-colored Tanager | Tángara sietecolores | *Tangara fastuosa* | `seven_colored_tanager` |
| FP117 | Green-headed Tanager | Tángara arcoíris | *Tangara seledon* | `green_headed_tanager` |
| FP118 | Red-necked Tanager | Tángara militar | *Tangara cyanocephala* | `red_necked_tanager` |
| FP119 | Scarlet Ibis | Corocora roja | *Eudocimus ruber* | `scarlet_ibis` |
| FP120 | Hoatzin | Hoazín | *Opisthocomus hoazin* | `hoatzin` |

## FP121 to FP135

![Seven colors and highlight from Harpy Eagle through Andean Condor](plate-09.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP121 | Harpy Eagle | Águila arpía | *Harpia harpyja* | `harpy_eagle` |
| FP122 | King Vulture | Zopilote rey | *Sarcoramphus papa* | `king_vulture` |
| FP123 | Sunbittern | Garza del sol | *Eurypyga helias* | `sunbittern` |
| FP124 | Crimson Topaz | Colibrí topacio | *Topaza pella* | `crimson_topaz` |
| FP125 | Tufted Coquette | Coqueta adornada | *Lophornis ornatus* | `tufted_coquette` |
| FP126 | Brazilian Ruby | Colibrí colirrojo | *Heliodoxa rubricauda* | `brazilian_ruby` |
| FP127 | Swallow-tailed Hummingbird | Colibrí golondrina | *Eupetomena macroura* | `swallow_tailed_hummingbird` |
| FP128 | Frilled Coquette | Coqueta magnífica | *Lophornis magnificus* | `frilled_coquette` |
| FP129 | Wire-tailed Manakin | Saltarín cola de alambre | *Pipra filicauda* | `wire_tailed_manakin` |
| FP130 | Blue Manakin | Saltarín azul | *Chiroxiphia caudata* | `blue_manakin` |
| FP131 | Marvelous Spatuletail | Colibrí cola de espátula | *Loddigesia mirabilis* | `marvelous_spatuletail` |
| FP132 | Chilean Woodstar | Picaflor de Arica | *Eulidia yarrellii* | `chilean_woodstar` |
| FP133 | Green-backed Firecrown | Colibrí austral | *Sephanoides sephaniodes* | `green_backed_firecrown` |
| FP134 | Magellanic Woodpecker | Carpintero de Magallanes | *Campephilus magellanicus* | `magellanic_woodpecker` |
| FP135 | Andean Condor | Cóndor andino | *Vultur gryphus* | `andean_condor` |

## FP136 to FP150

![Seven colors and highlight from Andean Flamingo through Hooded Grebe](plate-10.svg)

| ID | English | Español | Scientific name | Python key |
| --- | --- | --- | --- | --- |
| FP136 | Andean Flamingo | Flamenco andino | *Phoenicoparrus andinus* | `andean_flamingo` |
| FP137 | Chilean Flamingo | Flamenco chileno | *Phoenicopterus chilensis* | `chilean_flamingo` |
| FP138 | Andean Avocet | Avoceta andina | *Recurvirostra andina* | `andean_avocet` |
| FP139 | Plumbeous Rail | Gallineta pico pintado | *Pardirallus sanguinolentus* | `plumbeous_rail` |
| FP140 | Many-colored Rush Tyrant | Tachurí sietecolores | *Tachuris rubrigastra* | `many_colored_rush_tyrant` |
| FP141 | Chilean Swallow | Golondrina chilena | *Tachycineta leucopyga* | `chilean_swallow` |
| FP142 | Burrowing Parrot | Loro barranquero | *Cyanoliseus patagonus* | `burrowing_parrot` |
| FP143 | Austral Parakeet | Cachaña | *Enicognathus ferrugineus* | `austral_parakeet` |
| FP144 | Red-legged Cormorant | Cormorán de patas rojas | *Poikilocarbo gaimardi* | `red_legged_cormorant` |
| FP145 | Inca Tern | Gaviotín inca | *Larosterna inca* | `inca_tern` |
| FP146 | Patagonian Sierra Finch | Yal patagón | *Phrygilus patagonicus* | `patagonian_sierra_finch` |
| FP147 | Upland Goose | Cauquén común | *Chloephaga picta* | `upland_goose` |
| FP148 | Black-necked Swan | Cisne de cuello negro | *Cygnus melancoryphus* | `black_necked_swan` |
| FP149 | Coscoroba Swan | Cisne coscoroba | *Coscoroba coscoroba* | `coscoroba_swan` |
| FP150 | Hooded Grebe | Macá tobiano | *Podiceps gallardoi* | `hooded_grebe` |
