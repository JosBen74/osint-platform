"""
AI-assistent för OSINT-analys
Använder Claude API för att bistå med källidentifiering, bedömning och analys
"""
import os
from typing import List, Dict, Optional
from anthropic import Anthropic


class OSINTAssistant:
    """AI-assistent för OSINT-arbete"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initiera AI-assistenten

        Parameters:
        -----------
        api_key : str, optional
            Anthropic API-nyckel. Om None, hämtas från miljövariabel.
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY saknas")

        self.client = Anthropic(api_key=self.api_key)
        self.model = "claude-3-5-sonnet-20241022"

    def suggest_sources(self, analysis_area: str, pir: str, geographic_focus: Optional[str] = None) -> Dict:
        """
        Föreslå lämpliga källor baserat på analysområde

        Parameters:
        -----------
        analysis_area : str
            Analysområde (SOCMINT, GEOINT, etc.)
        pir : str
            Primary Intelligence Requirement
        geographic_focus : str, optional
            Geografiskt fokus

        Returns:
        --------
        Dict med föreslagna källor kategoriserade per typ
        """
        prompt = f"""Du är en OSINT-expert som hjälper till att identifiera lämpliga källor.

Analysområde: {analysis_area}
Informationsbehov: {pir}
Geografiskt fokus: {geographic_focus or 'Inte specificerat'}

Baserat på detta, föreslå relevanta OSINT-källor inom följande kategorier:
1. Sociala medier
2. Offentliga register
3. Nyhetsmedier
4. Geospatial data
5. Övrigt

För varje källa, ange:
- Namn på källan
- Typ av information man kan få
- Initial bedömning av tillförlitlighet (A-F skala)
- Hur man kan komma åt källan (API, webbscraping, manuell)

Svara i JSON-format."""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )

        return self._parse_source_suggestions(response.content[0].text)

    def assess_source(self, source_name: str, source_url: Optional[str], source_type: str) -> Dict:
        """
        Föreslå källbedömning (tillförlitlighet och trovärdighet)

        Parameters:
        -----------
        source_name : str
            Namnet på källan
        source_url : str, optional
            URL till källan
        source_type : str
            Typ av källa (social_media, public_records, etc.)

        Returns:
        --------
        Dict med föreslagen bedömning och motivering
        """
        prompt = f"""Du är en OSINT-expert som bedömer källors tillförlitlighet.

Källa: {source_name}
URL: {source_url or 'Inte tillgänglig'}
Typ: {source_type}

Bedöm denna källa enligt etablerade OSINT-kriterier:

Tillförlitlighet (A-F skala):
- A: Helt tillförlitlig
- B: Vanligtvis tillförlitlig
- C: Ganska tillförlitlig
- D: Vanligtvis inte tillförlitlig
- E: Otillförlitlig
- F: Kan inte bedömas

Trovärdighet (1-6 skala):
- 1: Bekräftad av andra källor
- 2: Trolig
- 3: Möjlig
- 4: Tveksam
- 5: Osannolik
- 6: Kan inte bedömas

Ange:
1. Tillförlitlighetsvärde (A-F)
2. Trovärdighets värde (1-6)
3. Motivering för bedömningen
4. Rekommendationer för verifiering

Svara i JSON-format med följande struktur:
{{
    "reliability": "X",
    "credibility": "Y",
    "rationale": "...",
    "verification_recommendations": ["...", "..."]
}}"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )

        return self._parse_assessment(response.content[0].text)

    def analyze_patterns(self, collected_data: List[Dict]) -> Dict:
        """
        Analysera mönster i insamlad data

        Parameters:
        -----------
        collected_data : List[Dict]
            Lista med insamlad data

        Returns:
        --------
        Dict med identifierade mönster och insikter
        """
        # Förbered data för analys
        data_summary = self._summarize_data(collected_data)

        prompt = f"""Du är en OSINT-analytiker som analyserar insamlad data.

Insamlad data (sammanfattning):
{data_summary}

Analysera datan och identifiera:
1. Återkommande mönster
2. Temporala trender (tidsmässiga mönster)
3. Geografiska mönster (om relevant)
4. Kopplingar mellan aktörer
5. Anomalier eller avvikelser
6. Kunskapsluckor

För varje identifierat mönster, ange:
- Beskrivning av mönstret
- Stödjande bevis från datan
- Konfidensgrad (Troligt, Möjligt, Osannolikt)

Svara i JSON-format."""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2500,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )

        return self._parse_analysis(response.content[0].text)

    def generate_report_draft(self, project_data: Dict, findings: Dict) -> str:
        """
        Generera utkast till rapport

        Parameters:
        -----------
        project_data : Dict
            Projektinformation
        findings : Dict
            Resultat och fynd

        Returns:
        --------
        Markdown-formaterat rapportutkast
        """
        prompt = f"""Du är en professionell OSINT-analytiker som skriver underrättelserapporter.

Projektinformation:
{project_data}

Huvudfynd:
{findings}

Skapa ett strukturerat rapportutkast enligt följande mall:

1. Sammanfattning (executive summary)
2. Inledning (syfte, avgränsning, bakgrund)
3. Metod (källor, verktyg, begränsningar)
4. Resultat (presentera fakta)
5. Analys (tolkning och insikter)
6. Slutsatser (med konfidensgrader)
7. Rekommendationer

Skriv i professionell ton, lämplig för myndighetsbruk.
Inkludera alltid källhänvisningar.
Markera osäkerheter tydligt.
Använd Markdown-formatering.
"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=4000,
            temperature=0.5,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.content[0].text

    def _parse_source_suggestions(self, response_text: str) -> Dict:
        """Parse AI-svar för källförslag"""
        import json
        try:
            # Försök extrahera JSON från svaret
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(response_text[start:end])
        except:
            pass

        # Fallback: returnera rå text
        return {"raw_response": response_text, "parsed": False}

    def _parse_assessment(self, response_text: str) -> Dict:
        """Parse AI-svar för källbedömning"""
        import json
        try:
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(response_text[start:end])
        except:
            pass

        return {"raw_response": response_text, "parsed": False}

    def _parse_analysis(self, response_text: str) -> Dict:
        """Parse AI-svar för analys"""
        import json
        try:
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start != -1 and end > start:
                return json.loads(response_text[start:end])
        except:
            pass

        return {"raw_response": response_text, "parsed": False}

    def _summarize_data(self, collected_data: List[Dict]) -> str:
        """Sammanfatta insamlad data för analys"""
        summary = f"Totalt antal datapunkter: {len(collected_data)}\n\n"

        # Sammanfatta per källa
        sources = {}
        for item in collected_data:
            source = item.get('source_name', 'Okänd')
            sources[source] = sources.get(source, 0) + 1

        summary += "Fördelning per källa:\n"
        for source, count in sources.items():
            summary += f"- {source}: {count} datapunkter\n"

        # Begränsa datamängd för att inte överskrida token-limit
        if len(collected_data) > 20:
            summary += f"\n(Visar urval av {min(20, len(collected_data))} datapunkter)\n\n"
            sample_data = collected_data[:20]
        else:
            sample_data = collected_data

        for i, item in enumerate(sample_data, 1):
            summary += f"\n{i}. {item.get('content', '')[:200]}...\n"
            summary += f"   Källa: {item.get('source_name', 'Okänd')}\n"
            summary += f"   Datum: {item.get('collected_at', 'Okänt')}\n"

        return summary
