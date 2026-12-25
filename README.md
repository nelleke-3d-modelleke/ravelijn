# Ravelijn Op den Zoom, Bergen op Zoom - FreeCAD

<a href="https://nelleke-3d-modelleke.github.io/ravelijn/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/ravelijn/)**

![ravelijn](renders/lucht.png)


Vestingeiland van Menno van Coehoorn (ca. 1700, rijksmonument 9251), in de huidige toestand: muren, aarden wal, poorten, vaste brug (1932), vlotbrug (RO&AD, 2014), paviljoen (RO&AD, 2015), gracht en oevers.

- `model/Ravelijn.FCStd` - model in mm; x = oost, y = noord, oorsprong RD 78840/390475, z 0 = waterpeil = NAP + 1,75 m.
- `scripts/bouw.sh` - bouwt het model opnieuw (ca. 10 s; FreeCAD moet draaien). OVERSCHRIJFT het FCStd: document eerst sluiten. Daarna in FreeCAD `scripts/inkleuren.py` draaien.
- `scripts/bouw_ravelijn.py` - alle maten; `scripts/renders.sh` - alle beelden; `scripts/render.sh --camera zuidwest|vlotbrug|...` voor een los beeld.
- `scripts/lokaal/` - laserhoogtekaart, luchtfoto, bomen en buurpanden.

## Herkomst
- [L] Laserhoogtemeting AHN (0,5 m) en luchtfoto (PDOK): omtrek en hoogte van muren en wal, paden, bruggen, paviljoen, poorten. Het grondlichaam is rechtstreeks uit de laserkaart gemaakt. Controle: `python3 scripts/controle_hoogte.py`.
- [F] Foto's: vorm van de verhoogde muurdelen, kanonkelderpoort, zijdeur, schietgaten, paviljoen.
- [A] Aangenomen: helling van de muren (13 cm per m), aantal en plaats van de schietgaten, binnenkant van de hoofdpoort, vorm van de twee ingangen in de wal, jukken van de vaste brug, breedte vlotbrug (3,6 m, van de luchtfoto), trap aan de stadskant, type kanon. De kazematten, de kanonkelder en de galerij zijn van binnen NIET gemodelleerd.
- Dat op het houten platform twee kanonnen staan is afgeleid uit de luchtfoto (vorm, schaduw, hoogte ca. 1 m); geen foto van dichtbij gevonden.

## Bronnen
- Monumentenregister 9251: https://monumentenregister.cultureelerfgoed.nl/monumenten/9251
- Geschiedenis, IJsselsteen, brug 1932, restauratie 2018: https://bergenopzoom.nu/en/ravelin/
- Vlotbrug: https://archello.com/project/the-ravelijn-bridge
- Paviljoen: https://www.archdaily.com/790342/kiosk-at-ravelijn-ro-and-ad-architecten (foto's alleen bekeken, niet opgenomen)
- Foto's in `referentie/`: Wikimedia Commons / RCE; maker en licentie per foto in `referentie/commons.json`.

## Renders
Bomen (plaats en hoogte uit de laserdata), grashalmen, struiken en buurpanden (3D BAG, ramen verzonnen) zijn aankleding in `render.py` en zitten niet in het FreeCAD-model.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/ravelijn/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
