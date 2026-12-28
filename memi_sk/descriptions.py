"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...). Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole. The examples stay in the nominative, as the
cards name them, and {count} is followed by the genitive plural, right for
any count from 5 up.
"""

DESCRIPTIONS = {
    # -- Geografia --
    "geografia:kraje": "Spoznaj všetkých {count} krajov Slovenska podľa fotografie z ich územia: Bratislavský, Žilinský, Banskobystrický či Košický kraj.",
    "geografia:mestá": "Spoznaj {count} slovenských miest podľa fotografie – Bratislava, Košice, Žilina, Banská Štiavnica, Bardejov a ďalšie.",
    "geografia:rieky": "Spoznaj {count} slovenských riek podľa mapy ich toku – Dunaj, Váh, Hron, Hornád, Ipeľ a ďalšie.",
    # -- Kultúra --
    "kultúra:jedlá": "Pomenuj {count} slovenských jedál a nápojov podľa fotografie – bryndzové halušky, strapačky, oštiepok, trdelník či slivovica.",
    "kultúra:pamiatky": "Spoznaj {count} pamiatok Slovenska podľa fotografie – hrady, zámky, chrámy a jaskyne: Bratislavský hrad, Bojnický zámok, Vlkolínec či Most SNP.",
    # -- Príroda --
    "príroda:rastliny": "Pomenuj {count} rastlín slovenskej prírody podľa fotografie – limba, kosodrevina, plesnivec alpínsky, buk lesný či smrek obyčajný.",
    "príroda:zvieratá": "Pomenuj {count} zvierat slovenskej prírody podľa fotografie – medveď hnedý, rys ostrovid, kamzík, svišť, zubor či bocian biely.",
    # -- Ľudia --
    "ľudia:20. storočie": "Kto je to? Spoznaj {count} osobností 20. storočia podľa portrétu – Milan Rastislav Štefánik, Alexander Dubček, Aurel Stodola či Andy Warhol.",
    "ľudia:do roku 1918": "Kto je to? Spoznaj {count} osobností slovenských dejín do roku 1918 podľa portrétu – Pribina, Ľudovít Štúr, Janko Kráľ či Hviezdoslav.",
    "ľudia:súčasnosť": "Kto je to? Spoznaj {count} súčasných osobností zo športu a politiky – Peter Sagan, Marek Hamšík, Marián Hossa či Zuzana Čaputová.",
    "ľudia:všetci": "Kto je to? Spoznaj {count} slávnych osobností Slovenska podľa portrétu – Ľudovít Štúr, M. R. Štefánik, Alexander Dubček, Peter Sagan či Andy Warhol.",
}
