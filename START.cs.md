# Začni tady

Chceš udělat filmový záběr a nikdy jsi nedělal/a s Blenderem ani s AI? Nevadí. Všechno udělá agent. Ty jen píšeš, co chceš vidět.

**Agent** je AI, která umí na tvém počítači spouštět programy. **Blender** je program na 3D, je zdarma.

## 1. Připrav agenta
Nainstaluj si agenta, například [Claude Code](https://claude.com/claude-code). Potřebuje placený účet Claude. Vytvoř prázdnou složku a otevři ji v něm.

Není ti 18? Účty a platební kartu musí řešit dospělý. Podívejte se spolu, od kolika let se smí služba používat.

## 2. Pošli mu tohle
```
Přečti https://github.com/zenkovski/blockout-to-film a řiď se souborem AGENTS.md.
Jsem úplný začátečník. Mluv se mnou česky a jednoduše.
Zjisti, co mi v počítači chybí, a nainstaluj to za mě.
Pak se mě zeptej, jaký záběr chci.
```
Agent se před instalací zeptá. Když souhlasíš, napiš „ano“.

## 3. Řekni, co chceš
Pošli obrázek nebo krátké video, které se ti líbí. Nebo to jen popiš:
```
Chci černé auto v noci v garáži. Kamera kolem něj pomalu jede. 5 sekund.
```
Nemusíš znát žádná odborná slova.

## 4. Podívej se a řekni, co změnit
Nejdřív dostaneš jednoduché šedé video z krabic. To je v pořádku. Zkouší se na něm jen pohyb a je zdarma. Piš normálně:
- „Kamera ať jede pomaleji.“
- „Auto dej víc doprava.“
- „Na konci chci vidět obličej.“

## 5. Hotové video
Agent ti nabídne dvě cesty:

| Cesta | Jak vypadá | Cena |
|---|---|---|
| **Blender** | auto nebo věc má pořád přesně stejný tvar | zdarma u tebe, jen to trvá déle |
| **Video model (AI)** | lidé, ulice, počasí | asi 0,50 až 1,30 $ za záběr |

Začni s Blenderem.

## Odkud vzít auta, stromy a domy
Nemusíš nic modelovat. Spousta věcí je zdarma a agent je najde za tebe:
- **[Sketchfab](https://sketchfab.com) je nejlepší na hlavní věc:** auta, domy, zvířata. Zapni filtr „Downloadable“. Účet je zdarma. U každého modelu se podívej na licenci. „CC BY“ znamená, že musíš uvést autora.
- [Poly Haven](https://polyhaven.com) je nejlepší na všechno okolo: stromy, kameny, zem, nebe. Můžeš to použít na cokoliv.

**Jak jsme stavěli scény my:**
1. Hlavní věc doprostřed, třeba auto.
2. Zem a cesta. Pak věci blízko, dál a úplně vzadu.
3. Kamera a pohyb v jednoduchém náhledu.
4. Nakonec světlo, nebe a trochu mlhy.

**Náš trik:** vezmi obyčejnou věc a udělej ji obrovskou. Houbu, šachovou figurku nebo měsíc.

![Zvenku, přes kameru, hotovo](docs/worlds.jpg)

**Všechno na jednom místě je v [3D bibli](docs/bible.md):** modely, prostředí, světlo, kamera, pohyb, AI video, render, střih. Je anglicky. Napiš agentovi: „Vysvětli mi z docs/bible.md, jak udělat …“

## Když je tvůj počítač pomalý
Video má 24 obrázků za sekundu. Počítač je počítá jeden po druhém, a to se jmenuje **render**. Můžeš si na to půjčit rychlé počítače přes internet, například u [Modal](https://modal.com).

- Základní plán dává každý měsíc 30 $ zdarma. Chce ale uloženou platební kartu.
- Víc karet najednou je rychlejší a stojí skoro stejně.
- Náš film s autem měl 406 obrázků. Na 5 kartách trval 12 minut a stál asi 3,50 $.
- Agent má pevný strop 25 $ za měsíc, takže se vejde do těch 30 $ zdarma. V nastavení Modalu nastav na 25 $ i **Workspace budget**. To je druhá pojistka.

Napiš agentovi:
```
Změř, jak dlouho by to trvalo na mém počítači. Pak mi řekni, kolik by to stálo a trvalo na Modalu.
Nic neplať bez mého ano.
```

## Když se něco pokazí
Zkopíruj chybu agentovi a napiš „oprav to“. Hesla a klíče do chatu nepiš.
