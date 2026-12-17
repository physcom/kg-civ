# Kyrgyzstan Civ

Kyrgyzstan drawn as a turn-based strategy map from public data. Every hex, town and number comes from a published
source.

![The map of Kyrgyzstan](og-image.png)

## What is on the map

- **Places:** the 7 oblasts and the cities of Bishkek and Osh, their 40 rayons and 15 cities, and 32 towns.
- **Terrain:** the Tian Shan and Alai relief, Issyk-Kul, Song-Köl, Chatyr-Köl and the Toktogul reservoir, and the
  rivers. Land cover comes from Sentinel-2 satellite pictures.
- **People:** the population at the start of 2023 and its change since 2021, by rayon, city and town.
- **Yields** for each oblast and for Bishkek and Osh, from 2024 figures:
  - Food: farm output
  - Production: fixed investment
  - Gold: gross regional product
  - Science: university graduates
  - Culture: hotel and restaurant sales
- **Lenses:**
  - People: density, growth, births, deaths and marriages.
  - Prosperity: wages and GRP per person.
  - Earthquakes.
  - Land: pasture, farmland, forest, built-up, bare ground, snow and ice.
- **Layers:** roads, rail, airports, power plants, mines, and wonders (World Heritage sites, parks, peaks, lakes and
  monuments).
- **Panels:** advisors, reports, an almanac of sources, and a world view.

Every figure is shown with its year. A missing figure is shown as missing, never as zero.

## Run it

It is a static site with no build step. Serve the folder with any static web server, for example:

```sh
python serve.py          # then open http://127.0.0.1:8765
```

Opening `index.html` straight from disk does not work, because browsers block module scripts and data requests on
`file://`.

To deploy it, upload the folder as it is to any static host (GitHub Pages, Netlify, Cloudflare Pages). For link
previews on social sites, put the site's full address in `og:url` in `index.html` and in front of `og-image.png`.

## Layout

| Path | What it is |
| --- | --- |
| `index.html`, `404.html`, `css/`, `js/` | The map application (the EarthCiv engine) |
| `data/kg/` | The Kyrgyzstan map data: hex world, oblasts, rayons, towns, lenses, layers and sources |
| `data/earth/`, `data/world-*.json` | The world view around the map |
| `data/editions.json`, `data/ports.json` | The map's entry in the menus |
| `DATA.md` | Every data source, its licence, and how the figures were made |

## Credits

The map engine is [EarthCiv](https://github.com/earthciv/earthciv) (MIT), which grew out of Andrej Karpathy's
[usaciv](https://karpathy.ai/usaciv/). The Kyrgyzstan edition and its data are by [physcom](https://github.com/physcom).

The code is under the MIT licence (`LICENSE`). The data keeps its sources' terms; `DATA.md` lists them:

- Boundaries: Ministry of Emergency Situations of the Kyrgyz Republic, via OCHA (CC BY-IGO).
- Statistics: National Statistical Committee of the Kyrgyz Republic.
- Roads, rail and town positions: © OpenStreetMap contributors (ODbL).
- Land cover: Impact Observatory, Microsoft and Esri (CC BY 4.0).
- Relief: NOAA. Earthquakes: USGS. Power plants: WRI (CC BY 4.0). Other places: Wikidata (CC0).
