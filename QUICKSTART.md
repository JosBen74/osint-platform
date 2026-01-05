# 🚀 Snabbstart - OSINT Intelligence Platform

## Installation och Setup (5 minuter)

### Steg 1: Installera beroenden

```bash
cd osint-platform
pip install -r requirements.txt
```

### Steg 2: Konfigurera API-nycklar

```bash
# Kopiera exempel-konfigurationen
cp config/config.example.yaml config/config.yaml
```

Redigera `config/config.yaml` och lägg till din Anthropic API-nyckel:

```yaml
ai:
  api_key: "din-api-nyckel-här"
```

Alternativt, sätt som miljövariabel:

```bash
# Windows (PowerShell)
$env:ANTHROPIC_API_KEY = "din-api-nyckel-här"

# Windows (CMD)
set ANTHROPIC_API_KEY=din-api-nyckel-här

# Linux/Mac
export ANTHROPIC_API_KEY="din-api-nyckel-här"
```

### Steg 3: Starta applikationen

```bash
streamlit run app/main.py
```

Applikationen öppnas automatiskt i din webbläsare på http://localhost:8501

## Första OSINT-projektet (5 minuter)

### 1. Skapa Projekt
- Klicka på "🆕 Skapa nytt projekt"
- Fyll i projektnamn (t.ex. "Test - Företagsanalys Göteborg")
- Ange ditt namn som analytiker
- Beskriv kort projektet
- Klicka "Skapa projekt och fortsätt"

### 2. Definiera Analysområde
- Välj typ av analys (t.ex. "Företags- och ekonomisk analys")
- Ange geografisk avgränsning (t.ex. "Kommun" - kod "1480" för Göteborg)
- Välj tidsperiod
- Klicka "Nästa steg →"

### 3. Specificera Informationsbehov (PIR)
- Skriv din huvudfråga, exempel:
  - "Vilka är de största privata arbetsgivarna i Göteborg?"
  - "Vilka företag i länet arbetar med grön teknologi?"
  - "Hur har antalet konkurser utvecklats senaste året?"
- Lägg till 1-2 sekundära frågor
- Klicka "Spara och fortsätt →"

### 4. Källidentifiering
- Klicka "🤖 Be AI föreslå källor"
- AI analyserar ditt informationsbehov och föreslår relevanta källor
- Granska förslagen
- Lägg till egna källor vid behov
- Klicka "Nästa steg →"

### 5. Datainsamling (Under utveckling)
- För tillfället: simulerad funktionalitet
- Framtida funktioner: automatisk datainsamling från API:er och källor

## Vad händer nu?

Du har nu skapat ditt första OSINT-projekt! Plattformen guidar dig genom:

✅ **Planering** - Definiera vad du vill undersöka
✅ **Källidentifiering** - AI föreslår relevanta källor
🚧 **Datainsamling** - Under utveckling
🚧 **Källbedömning** - Under utveckling
🚧 **Analys** - Under utveckling
🚧 **Rapportering** - Under utveckling

## Aktuell Status: MVP (v0.1.0)

### ✅ Fungerar nu:
- Projekthantering
- Guidat wizard-interface
- AI-assisterad källidentifiering
- PIR-definition (Priority Intelligence Requirements)
- Grundläggande datamodeller

### 🚧 Under utveckling:
- Datainsamling (API-integrationer, webskrapning)
- Källbedömning (A-F / 1-6 skalan)
- Strukturerad analys (SAT-metoder)
- Rapportgenerering (PDF/Word-export)
- Metadata-analys (EXIF, geolokalisering)
- Tidslinje-visualisering
- Nätverksanalys

## Nästa Steg

### För utvecklare:

1. **Implementera datasamlare:**
   - Se `app/collectors/base_collector.py` (ska skapas)
   - Skapa samlar för specifika källor (SCB API, sociala medier, etc.)

2. **Utveckla rapportgenerator:**
   - Använd `app/models/report.py`
   - Implementera PDF/Word-export med reportlab/python-docx

3. **Lägg till källbedömning:**
   - Implementera `app/backend/source_assessor.py`
   - Integrera AI-assistans för bedömningsförslag

### För användare:

1. **Testa wizard-flödet** med olika typer av projekt
2. **Ge feedback** på användargränssnittet
3. **Identifiera kritiska funktioner** som behöver prioriteras

## Felsökning

### "ANTHROPIC_API_KEY saknas"
- Kontrollera att du har lagt till API-nyckeln i config/config.yaml
- Eller sätt som miljövariabel (se Steg 2 ovan)

### "ModuleNotFoundError"
- Kör: `pip install -r requirements.txt`
- Kontrollera att du är i rätt katalog

### Streamlit startar inte
- Kontrollera att port 8501 inte används av annan applikation
- Prova att ange annan port: `streamlit run app/main.py --server.port 8502`

## Support och Dokumentation

- **README.md** - Komplett projektdokumentation
- **OSINT_SKILL.md** - Fullständig OSINT-metodologi och verktyg
- **config/config.example.yaml** - Alla konfigurationsalternativ

## Bidrag

Detta projekt är under aktiv utveckling för Länsstyrelsen Västra Götaland.

För frågor och förslag, kontakta utvecklingsteamet.

---

**Lycka till med ditt OSINT-arbete! 🔍**
