# OSINT Intelligence Platform

Guidat OSINT-verktyg för systematisk underrättelseinhämtning och rapportering enligt internationella standarder.

## Översikt

Detta verktyg guidar analytiker stegvis genom hela OSINT-processen:

1. **Planering** - Definiera analysområde och informationsbehov (PIR)
2. **Källidentifiering** - AI-assisterad rekommendation av relevanta källor
3. **Datainsamling** - Automatisk inhämtning från olika källor
4. **Källbedömning** - AI-assisterad bedömning enligt A-F / 1-6 skalan
5. **Analys** - Strukturerad analys med SAT-metoder
6. **Rapportering** - Automatisk generering av underrättelserapporter

## Funktioner

### Guidat Arbetsflöde
- Wizard-baserat interface som leder användaren genom OSINT-processen
- Kontextbaserade rekommendationer för varje steg
- Projekthantering för flera parallella utredningar

### AI-Assisterad Analys
- Automatisk källidentifiering baserat på analysområde
- AI-förslag för källbedömning (tillförlitlighet & trovärdighet)
- Intelligent rapportgenerering enligt OSINT-mallar

### Modulär Datainsamling
- Social media (Twitter/X, Telegram, Facebook)
- Offentliga register (SCB, Bolagsverket, etc.)
- Metadata-analys (EXIF, dokument)
- RSS och nyhetsbevakning
- Webskrapning och API-integrationer

### Strukturerad Rapportering
- Fullständiga underrättelserapporter enligt mall
- Snabba briefing-rapporter
- Tidslinje-visualiseringar
- Nätverkskartor
- Export till PDF, Word, Markdown

## Installation

```bash
# Klona projektet
cd osint-platform

# Installera beroenden
pip install -r requirements.txt

# Konfigurera API-nycklar
cp config/config.example.yaml config/config.yaml
# Redigera config.yaml med dina API-nycklar

# Starta applikationen
streamlit run app/main.py
```

## Användning

### 1. Skapa Nytt Projekt

Starta applikationen och skapa ett nytt OSINT-projekt:
- Namnge projektet
- Definiera analysområde (geografiskt, tematiskt, temporärt)
- Ange informationsbehov (PIR - Priority Intelligence Requirements)

### 2. Källidentifiering

Verktyget föreslår relevanta källor baserat på ditt analysområde:
- Sociala medier för SOCMINT
- Offentliga register för företags-/persondata
- Nyhetsmedier för aktuella händelser
- Geospatial data för lokaliseringsanalys

### 3. Datainsamling

Konfigurera och kör datainsamlare:
- Välj källor från förslag
- Konfigurera sökparametrar
- Kör automatisk insamling
- Granska och godkänn data

### 4. Källbedömning

Verktyget föreslår bedömning som du kan justera:
- Tillförlitlighet (A-F)
- Trovärdighet (1-6)
- Historik för kända källor
- Korskontroll mot andra källor

### 5. Analys

Använd strukturerade analytiska tekniker:
- ACH (Analysis of Competing Hypotheses)
- Tidslinje-konstruktion
- Nätverksanalys
- Mönsterigenkänning

### 6. Rapportering

Generera rapport automatiskt:
- Välj rapporttyp (fullständig, briefing, tidslinje)
- Granska och redigera
- Exportera till önskat format
- Spara för spårbarhet

## Projektstruktur

```
osint-platform/
├── app/
│   ├── main.py                 # Huvudapplikation (Streamlit)
│   ├── frontend/               # UI-komponenter
│   │   ├── wizard.py          # Stegvis guide
│   │   ├── dashboard.py       # Projektöversikt
│   │   └── report_viewer.py   # Rapportvisning
│   ├── backend/                # Kärnlogik
│   │   ├── project_manager.py # Projekthantering
│   │   ├── ai_assistant.py    # AI-integration
│   │   ├── source_assessor.py # Källbedömning
│   │   └── report_generator.py # Rapportgenerering
│   ├── collectors/             # Datasamlare (pluggbar)
│   │   ├── base_collector.py  # Bas-klass
│   │   ├── social_media.py    # Social media
│   │   ├── public_records.py  # Offentliga register
│   │   ├── metadata.py        # EXIF/metadata
│   │   └── web_scraper.py     # Webskrapning
│   ├── models/                 # Datamodeller
│   │   ├── project.py
│   │   ├── source.py
│   │   └── report.py
│   └── utils/                  # Hjälpfunktioner
│       ├── validation.py
│       └── formatting.py
├── data/                       # Data och databas
│   ├── projects/              # Projektdata
│   ├── sources/               # Källor och rådata
│   └── reports/               # Genererade rapporter
├── config/
│   ├── config.yaml            # Konfiguration
│   └── sources_database.yaml  # Fördefinierade källor
├── templates/                  # Rapportmallar
│   └── intelligence_report.md
├── requirements.txt
└── README.md
```

## Konfiguration

### API-Nycklar

```yaml
# config/config.yaml
api_keys:
  anthropic: "your-claude-api-key"  # För AI-assistans
  twitter: "your-twitter-api-key"   # För Twitter/X
  # Lägg till fler vid behov

database:
  type: sqlite
  path: data/osint.db

logging:
  level: INFO
  file: data/osint.log
```

### Fördefinierade Källor

```yaml
# config/sources_database.yaml
sources:
  - name: "SCB API"
    type: public_records
    reliability: A
    url: "https://api.scb.se"
    description: "Statistiska Centralbyrån - officiell statistik"

  - name: "Bolagsverket"
    type: public_records
    reliability: A
    url: "https://bolagsverket.se"
    description: "Företagsregistrering och årsredovisningar"
```

## Säkerhet och Compliance

- **GDPR-kompatibel**: Endast öppna källor, respekterar personlig integritet
- **Dataskydd**: Kryptering av känslig projektdata
- **Audit Trail**: Fullständig loggning av alla operationer
- **Rollbaserad åtkomst**: Stöd för olika användarnivåer

## Teknisk Stack

- **Frontend**: Streamlit (Python-baserad webGUI)
- **Backend**: Python 3.11+
- **Databas**: SQLite (enkelt) eller PostgreSQL (produktion)
- **AI**: Anthropic Claude API
- **Databehandling**: pandas, numpy
- **Visualisering**: plotly, networkx
- **Export**: reportlab (PDF), python-docx (Word)

## Utveckling

### Lägga till Ny Datasamlare

```python
# app/collectors/my_collector.py
from .base_collector import BaseCollector

class MyCollector(BaseCollector):
    def __init__(self, config):
        super().__init__(config)

    def collect(self, query):
        # Implementera datainsamling
        pass

    def validate(self, data):
        # Validera data
        pass
```

### Lägga till Ny Rapporttyp

```python
# app/backend/report_generator.py
def generate_custom_report(project_data):
    # Implementera rapportgenerering
    pass
```

## Bidrag

Detta projekt utvecklas för Länsstyrelsen Västra Götaland.

## Licens

Intern användning - Länsstyrelsen Västra Götaland

## Support

För frågor och support, kontakta utvecklingsteamet.

## Version

**v0.1.0** - Initial version (Idéstadium)

## Roadmap

### Fas 1 - MVP (Minimum Viable Product)
- [ ] Grundläggande wizard-interface
- [ ] AI-assisterad källidentifiering
- [ ] Enkel datainsamling (manuell + API)
- [ ] Grundläggande rapportgenerering
- [ ] SQLite-databas

### Fas 2 - Utökad Funktionalitet
- [ ] Fler datasamlare (social media, RSS)
- [ ] Metadata-analys (EXIF)
- [ ] Tidslinje-visualisering
- [ ] Källdatabas med historik
- [ ] Export till PDF/Word

### Fas 3 - Avancerade Funktioner
- [ ] Nätverksanalys och visualisering
- [ ] Real-time monitoring
- [ ] Kollaborativa projekt (multi-user)
- [ ] Avancerad AI-assisterad analys
- [ ] Integration med externa OSINT-verktyg

### Fas 4 - Produktion
- [ ] Säkerhetsaudit
- [ ] Användartester
- [ ] Dokumentation och utbildning
- [ ] Deployment och support
