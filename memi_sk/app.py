"""Memi Slovakia - practice your memory about Slovakia."""

import os

from memi_engine import MemiConfig, create_app

# Import providers to register them
import memi_sk.providers  # noqa: F401
from memi_sk.descriptions import DESCRIPTIONS

# The home page opens on the menu, and its empty card shows Slovakia's outline in one colour above
# "vyber kategóriu". The engine has no setting for that, so this rides on
# analytics_html (raw HTML at the bottom of every page, after app.js); loading
# a category replaces the card's text, so the map goes with it.
# static/map-slovakia.png: the outline of Wikimedia Commons' "Flag-map of Slovakia.svg"
# by Stasyan117 (CC BY-SA 4.0), in one colour.
HOME_CARD_HTML = """
<style>
    #status.home { width: 100%; text-align: center; }
    #status .home-map, #done-art .home-map { display: block; max-width: 80%; max-height: calc(min(500px, 90vw) * 0.6); margin: 0 auto 1.5rem; }
</style>
<script>
(function () {
    var status = document.getElementById('status');
    if (status && status.textContent.trim() === 'vyber kategóriu') {
        status.classList.add('home');
        status.insertAdjacentHTML('afterbegin', '<img class="home-map" src="/static/map-slovakia.png" alt="Slovensko">');
    }
})();
</script>
"""

config = MemiConfig(
    analytics_html=(
        '<script data-goatcounter="https://memi-sk.goatcounter.com/count"'
        ' async src="//gc.zgo.at/count.js"></script>'
    ) + HOME_CARD_HTML,
    # What the page tells Google and screen readers it is: this game
    # is Slovak, not the engine's default English.
    html_lang="sk",
    # Details panel beside the card on reveal: the Wikipedia intro (in
    # Slovak where it exists) and, for places, a map.
    layout="enriched",
    title="memi slovensko",
    subtitle="precvič si pamäť",
    # Search and link previews (see memi_engine/seo.py): what Google shows
    # for the home page and for each category's landing page.
    description="Obrázkový kvíz o Slovensku zadarmo: spoznaj kraje, mestá, pamiatky, rieky, jedlá, zvieratá a slávne osobnosti. Bez registrácie.",
    home_title="memi slovensko — obrázkový kvíz o Slovensku",
    category_title="{category} — obrázkový kvíz | {title}",
    category_description="{category} – počet kariet: {count}. {description}",
    category_intro="Počet kariet v tejto kategórii: {count}. Pozri sa na obrázok a skús ho pomenovať skôr, než odhalíš odpoveď.",
    # What each category is: its page's intro, the side panel and its search
    # snippet, in place of category_intro (see descriptions.py).
    category_descriptions=DESCRIPTIONS,
    # IndexNow (Bing and others): public by design, served at /<key>.txt.
    indexnow_key="1b0213ab077d4c96906655385846cb2a",
    favicon_color="#0B4EA2",
    footers={
        "osm": (
            'Mapy riek: <a href="https://www.openstreetmap.org/copyright"'
            ' target="_blank" rel="noopener"'
            ' style="color:var(--tag-secondary);">© prispievatelia OpenStreetMap</a>'
            " a Natural Earth"
        ),
    },
    sponsor_url="https://github.com/sponsors/filias",
    sponsor_text="podporiť",
    # The memi.games landing page, then every other public edition (memi
    # mallorca is private), in the landing page's order.
    related_sites=[
        {"name": "memi.games", "url": "https://memi.games"},
        {"name": "memi world", "url": "https://world.memi.games"},
        {"name": "memi portugal", "url": "https://pt.memi.games"},
        {"name": "memi lisboa", "url": "https://lx.memi.games"},
        {"name": "memi united states", "url": "https://us.memi.games"},
        {"name": "memi pyrenees", "url": "https://py.memi.games"},
        {"name": "memi kraków", "url": "https://kr.memi.games"},
        {"name": "memi romania", "url": "https://ro.memi.games"},
    ],
    label_related_sites="ďalšie hry memi",
    about_html="""
        <p>Memi Slovensko je pamäťová hra o Slovensku. Kraje, pamiatky,
        jedlá, slávne osobnosti &mdash; vždy je čo nové objaviť alebo si
        pripomenúť.</p>

        <h2>Ako hrať</h2>
        <p>Vyber kategóriu, pozri sa na obrázok a skús uhádnuť, čo to je,
        skôr než odhalíš odpoveď. Žiadne účty, žiadne body, žiadny časový
        limit.</p>
        <p>V spodnej lište nájdeš niekoľko pomocníkov:</p>
        <ul>
            <li><strong>nápovedy:</strong> zapne postupné nápovedy
            písmen &mdash; najprv odhalí prvé písmeno, potom ďalšie, a
            tak ďalej. Užitočné, keď máš odpoveď na jazyku.</li>
            <li><strong>zistiť viac:</strong> objaví sa pri odhalení a
            otvorí článok na Wikipédii (alebo zdrojovú stránku) k
            položke, aby si si o nej mohol prečítať viac.</li>
            <li><strong>nahlásiť:</strong> označ kartu, ak obrázok
            nezodpovedá odpovedi (zlý obrázok, rozbitá miniatúra a
            podobne).</li>
        </ul>
        <p>Hrať sa dá dvoma spôsobmi:</p>
        <ul>
            <li><strong>Pre učenie:</strong> keď položku nepoznáš, odhal
            odpoveď a klikni na odkaz <em>zistiť viac</em>, aby si si o
            nej prečítal. Každé vystavenie posilňuje spojenie medzi
            obrazom a názvom.</li>
            <li><strong>Pre vlastný test:</strong> keď ti kategória príde
            známa, prejdi ju a pozri, koľko z nej dokážeš pomenovať bez
            odhalenia.</li>
        </ul>

        <h2>Prečo to funguje</h2>
        <p>Toto je jednoduchá forma <em>aktívneho vybavovania</em>
        &mdash; ťahania informácií z pamäte namiesto opakovaného čítania.
        <em>Testovací efekt</em>, dobre zdokumentovaný v kognitívnej
        psychológii, ukazuje, že vybavovacia prax vytvára trvalejšie
        pamäťové stopy než samotné opakované vystavovanie.</p>
        <p>Keďže je každý podnet obraz, hra využíva aj <em>efekt
        nadradenosti obrazu</em>: obrázky sa kódujú bohatšie než slová a
        ľahšie sa neskôr vybavujú. Pomenovanie položky je forma
        <em>vybavovania s nápovedou</em>, ktorá leží medzi jednoduchým
        rozpoznaním (&bdquo;videl som to už?&ldquo;) a <em>voľným
        vybavovaním</em> bez pomoci.</p>
        <p>Krátke a časté sedenia fungujú lepšie než dlhé &mdash;
        <em>efekt rozloženia</em>. Pár minút denne stačí.</p>

        <p>Mapa na úvodnej stránke: obrys <a href="https://commons.wikimedia.org/wiki/File:Flag-map_of_Slovakia.svg">mapy od Stasyan117</a>, CC BY-SA 4.0.</p>
    """,
    label_theme="téma",
    label_about="o memi",
    label_report="nahlásiť",
    label_reported="nahlásené",
    label_clues_on="nápovedy: áno",
    label_clues_off="nápovedy: nie",
    label_show_letter="ukázať písmeno",
    label_pick_category="vyber kategóriu",
    label_loading="načítava sa...",
    label_all_done="hotovo! klikni na nový začiatok",
    label_click_to_reveal="klikni na obrázok pre odhalenie odpovede",
    label_click_for_new="klikni znova pre ďalší",
    label_back="späť k hre",
    label_more="zistiť viac",
    label_all="všetky",
    label_open_map="otvoriť mapu",
    label_listen="vypočuť",
    label_share="zdieľať",
    label_link_copied="odkaz skopírovaný",
    label_ask_friend="spýtať sa kamaráta",
    label_share_answer="zdieľať odpoveď",
    label_card_copied="karta skopírovaná",
    label_what_is_it="čo je to?",
    label_card_count="počet kariet: {count} z {total}",
    label_card_total="počet kariet: {total}",
    label_card_progress="karta {seen} z {count}",
    # The "all done" card shows the same map as the home card.
    done_html='<img class="home-map" src="/static/map-slovakia.png" alt="Slovensko">',
)

instance_static = os.path.join(os.path.dirname(__file__), "..", "static")
app = create_app(config, instance_static=instance_static)

if __name__ == "__main__":
    app.run(debug=True, port=8087)
