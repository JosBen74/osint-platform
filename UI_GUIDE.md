# 🖥️ OSINT Platform - Gränssnittsguide

## Startskärm

När du öppnar http://localhost:8501 ser du:

```
┌────────────────────────────────────────────────────────────────┐
│ Sidebar                     │  Huvudområde                      │
│                            │                                    │
│ 🔍 OSINT Platform          │  🔍 OSINT Intelligence Platform   │
│ Länsstyrelsen Västra       │  Välkommen till din OSINT-assistent│
│ Götaland                   │                                    │
│ ─────────────────────     │  Detta verktyg guidar dig stegvis │
│                            │  genom hela OSINT-processen:       │
│                            │                                    │
│                            │  1. 📋 Projektstart                │
│                            │  2. 🎯 Analysområde                │
│                            │  3. ❓ Informationsbehov           │
│                            │  4. 🔍 Källidentifiering           │
│                            │  5. 📥 Datainsamling               │
│                            │  6. ⚖️ Källbedömning               │
│                            │  7. 🧠 Analys                      │
│                            │  8. 📄 Rapportering                │
│                            │                                    │
│                            │  ┌───────────────┐                 │
│                            │  │ 🆕 Skapa nytt │                 │
│                            │  │    projekt    │                 │
│                            │  └───────────────┘                 │
│                            │                                    │
│                            │  📂 Öppna projekt (inaktiverat)    │
│                            │  📚 Dokumentation (inaktiverat)    │
│                            │                                    │
│ Version 0.1.0 (MVP)       │                                    │
└────────────────────────────────────────────────────────────────┘
```

## Steg 1: Projektstart

Efter att ha klickat "Skapa nytt projekt":

```
┌────────────────────────────────────────────────────────────────┐
│ Sidebar                     │  Huvudområde                      │
│                            │                                    │
│ 🔍 OSINT Platform          │  Wizard Progress:                  │
│ Länsstyrelsen VG           │  ✅📋  ⚪🎯  ⚪❓  ⚪🔍  ⚪📥  ⚪⚖️  ⚪🧠  ⚪📄│
│ ─────────────────────     │  Projektstart  Analysområde ...    │
│                            │  ────────────────────────────────  │
│                            │                                    │
│                            │  📋 Skapa nytt OSINT-projekt       │
│                            │                                    │
│                            │  Välkommen till OSINT Intelligence │
│                            │  Platform! Detta verktyg guidar... │
│                            │                                    │
│                            │  ┌─ Projektinformation ─────────┐ │
│                            │  │                               │ │
│                            │  │ Projektnamn *                 │ │
│                            │  │ [___________________________] │ │
│                            │  │                               │ │
│                            │  │ Analytiker *                  │ │
│                            │  │ [___________________________] │ │
│                            │  │                               │ │
│                            │  │ Ärendenummer                  │ │
│                            │  │ [___________________________] │ │
│                            │  │                               │ │
│                            │  │ Taggar                        │ │
│                            │  │ [___________________________] │ │
│                            │  │                               │ │
│                            │  │ Projektbeskrivning *          │ │
│                            │  │ [___________________________] │ │
│                            │  │ [___________________________] │ │
│                            │  │                               │ │
│                            │  │  [Skapa projekt och fortsätt] │ │
│                            │  │                               │ │
│                            │  └───────────────────────────────┘ │
│                            │                                    │
│ Version 0.1.0 (MVP)       │                                    │
└────────────────────────────────────────────────────────────────┘
```

## Steg 2: Analysområde

Efter att projekt är skapat:

```
┌────────────────────────────────────────────────────────────────┐
│ Sidebar                     │  Huvudområde                      │
│                            │                                    │
│ 🔍 OSINT Platform          │  Wizard Progress:                  │
│                            │  ✅📋  🔵🎯  ⚪❓  ⚪🔍  ⚪📥  ⚪⚖️  ⚪🧠  ⚪📄│
│ ─────────────────────     │  ────────────────────────────────  │
│ Aktivt projekt             │                                    │
│ **Mitt OSINT-projekt**     │  🎯 Definiera analysområde         │
│ Status: planering          │                                    │
│                            │  ℹ️ Projekt: Mitt OSINT-projekt    │
│ [📁 Avsluta projekt]       │                                    │
│ ─────────────────────     │  Vilket typ av undersökning ska    │
│                            │  genomföras?                       │
│ Tidigare projekt           │                                    │
│ 📋 Mitt OSINT-projekt      │  ┌─ Typ av analys ──────────────┐ │
│                            │  │ Välj analysområde:            │ │
│                            │  │ ▼ [SOCMINT - Social Media...] │ │
│                            │  │                               │ │
│                            │  │ Geografisk avgränsning:       │ │
│                            │  │ ▼ [Kommun                   ] │ │
│                            │  │                               │ │
│                            │  │ Kommunkod:                    │ │
│                            │  │ [1480_____________________]   │ │
│                            │  └───────────────────────────────┘ │
│                            │                                    │
│                            │  ┌─ Temporal avgränsning ────────┐│
│                            │  │ Tidsperiod:                   ││
│                            │  │ ○ Aktuell situation           ││
│                            │  │ ● Specifik tidsperiod         ││
│                            │  │ ○ Historisk analys            ││
│                            │  │                               ││
│                            │  │ Från: [2024-01-01]            ││
│                            │  │ Till: [2024-12-31]            ││
│                            │  └───────────────────────────────┘│
│                            │                                    │
│                            │  [← Tillbaka]  [Nästa steg →]     │
│                            │                                    │
│ Version 0.1.0 (MVP)       │                                    │
└────────────────────────────────────────────────────────────────┘
```

## Steg 3: Informationsbehov (PIR)

```
┌────────────────────────────────────────────────────────────────┐
│ Sidebar                     │  Huvudområde                      │
│                            │                                    │
│ 🔍 OSINT Platform          │  Wizard Progress:                  │
│                            │  ✅📋  ✅🎯  🔵❓  ⚪🔍  ⚪📥  ⚪⚖️  ⚪🧠  ⚪📄│
│ ─────────────────────     │  ────────────────────────────────  │
│ Aktivt projekt             │                                    │
│ **Mitt OSINT-projekt**     │  ❓ Priority Intelligence          │
│ Status: planering          │     Requirements (PIR)             │
│                            │                                    │
│                            │  ℹ️ Projekt: Mitt OSINT-projekt    │
│                            │                                    │
│                            │  PIR definierar vilken information │
│                            │  du behöver samla in...            │
│                            │                                    │
│                            │  ┌─ Primärt informationsbehov ───┐│
│                            │  │ Den huvudsakliga frågan...    ││
│                            │  │                               ││
│                            │  │ Primär frågeställning *       ││
│                            │  │ ┌───────────────────────────┐ ││
│                            │  │ │ Vilka företag i Västra    │ ││
│                            │  │ │ Götaland är involverade...│ ││
│                            │  │ │                           │ ││
│                            │  │ └───────────────────────────┘ ││
│                            │  └───────────────────────────────┘│
│                            │                                    │
│                            │  ┌─ Sekundära frågeställningar ──┐│
│                            │  │ Antal sekundära frågor: [2 ▼]││
│                            │  │                               ││
│                            │  │ Sekundär fråga 1              ││
│                            │  │ [___________________________] ││
│                            │  │                               ││
│                            │  │ Sekundär fråga 2              ││
│                            │  │ [___________________________] ││
│                            │  └───────────────────────────────┘│
│                            │                                    │
│                            │  [← Tillbaka] [Spara och fortsätt]│
│                            │                                    │
│ Version 0.1.0 (MVP)       │                                    │
└────────────────────────────────────────────────────────────────┘
```

## Steg 4: Källidentifiering (med AI)

```
┌────────────────────────────────────────────────────────────────┐
│ Sidebar                     │  Huvudområde                      │
│                            │                                    │
│ 🔍 OSINT Platform          │  Wizard Progress:                  │
│                            │  ✅📋  ✅🎯  ✅❓  🔵🔍  ⚪📥  ⚪⚖️  ⚪🧠  ⚪📄│
│ ─────────────────────     │  ────────────────────────────────  │
│ Aktivt projekt             │                                    │
│ **Mitt OSINT-projekt**     │  🔍 Källidentifiering              │
│ Status: insamling          │                                    │
│                            │  ℹ️ Projekt: Mitt OSINT-projekt    │
│                            │                                    │
│                            │  Baserat på ditt analysområde och  │
│                            │  informationsbehov kommer AI...    │
│                            │                                    │
│                            │  ▼ 📋 Ditt informationsbehov (PIR) │
│                            │    Primär fråga: Vilka företag...  │
│                            │    Sekundära frågor:               │
│                            │    - Vilka geografiska områden...  │
│                            │                                    │
│                            │  ┌──────────────────────────────┐ │
│                            │  │  🤖 Be AI föreslå källor     │ │
│                            │  └──────────────────────────────┘ │
│                            │                                    │
│                            │  Föreslagna källor                 │
│                            │  ▼ 📁 Offentliga register          │
│                            │    **SCB API**                     │
│                            │    Statistiska Centralbyrån...     │
│                            │    Tillförlitlighet: A             │
│                            │                                    │
│                            │    **Bolagsverket**                │
│                            │    Företagsregistrering och...     │
│                            │    Tillförlitlighet: A             │
│                            │                                    │
│                            │  Lägg till källor manuellt         │
│                            │  Källnamn: [_________________]     │
│                            │  Typ: [Offentligt register  ▼]    │
│                            │  [Lägg till källa]                 │
│                            │                                    │
│                            │  Valda källor                      │
│                            │  - SCB API               [🗑️]     │
│                            │  - Bolagsverket          [🗑️]     │
│                            │                                    │
│                            │  [← Tillbaka]  [Nästa steg →]     │
│                            │                                    │
│ Version 0.1.0 (MVP)       │                                    │
└────────────────────────────────────────────────────────────────┘
```

## Färgschema

Streamlit använder:
- 🔵 **Blått** för aktiva element
- ✅ **Grönt** för slutförda steg
- ⚪ **Grått** för kommande steg
- 🔴 **Rött** för fel och varningar
- 📘 **Info-boxar** i ljusblått
- ⚠️ **Varningar** i gult

## Interaktiva Element

### Knappar
- **Primary buttons** (blå): Huvudåtgärder som "Nästa steg"
- **Secondary buttons** (grå): Tillbaka, avbryt
- **Icon buttons**: 🗑️ för radera

### Formulär
- Textfält med placeholder-text
- Dropdown-menyer för val
- Datumväljare för temporal avgränsning
- Text-områden för längre texter

### Expanderbara sektioner
- `▼` visar att en sektion kan expanderas
- `▶` visar kollapsad sektion

## Responsivt

Gränssnittet anpassar sig automatiskt till:
- Desktop (full bredd)
- Tablet (kolumner staplas)
- Mobil (vertikal layout)

## Keyboard Shortcuts

- `Tab`: Navigera mellan fält
- `Enter`: Submitta formulär
- `Esc`: Stäng dialogs
- `Ctrl+K`: Sök (om implementerat)

---

**För att se detta live:** Öppna http://localhost:8501 i din webbläsare!
