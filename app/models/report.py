"""
Datamodeller för rapporter
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Optional
from enum import Enum


class ReportType(Enum):
    """Rapporttyp"""
    INTELLIGENCE = "underrättelserapport"
    BRIEFING = "briefing"
    TIMELINE = "tidslinje"
    NETWORK = "nätverksanalys"


class ConfidenceLevel(Enum):
    """Konfidensnivå"""
    ALMOST_CERTAIN = "Nästan säkert (95-100%)"
    LIKELY = "Troligt (75-94%)"
    POSSIBLE = "Möjligt (50-74%)"
    UNLIKELY = "Osannolikt (25-49%)"
    VERY_UNLIKELY = "Mycket osannolikt (5-24%)"
    ALMOST_IMPOSSIBLE = "Nästan omöjligt (0-4%)"


@dataclass
class Conclusion:
    """Slutsats med konfidensnivå"""
    statement: str
    confidence: ConfidenceLevel
    supporting_evidence: List[str] = field(default_factory=list)
    rationale: Optional[str] = None


@dataclass
class AlternativeHypothesis:
    """Alternativ hypotes"""
    hypothesis: str
    status: str  # "Förkastades", "Behölls", "Kräver mer information"
    reasoning: str


@dataclass
class Recommendation:
    """Rekommendation"""
    priority: int  # 1=Akut, 2=Kortsiktig, 3=Långsiktig
    title: str
    rationale: str
    suggested_action: str
    timeframe: Optional[str] = None


@dataclass
class TimelineEvent:
    """Händelse i tidslinje"""
    date: datetime
    description: str
    source_ids: List[str] = field(default_factory=list)
    confidence: Optional[ConfidenceLevel] = None


@dataclass
class Actor:
    """Aktör i analysen"""
    name: str
    role: Optional[str] = None
    location: Optional[str] = None
    relevance: str
    network_connections: List[str] = field(default_factory=list)
    activity: Optional[str] = None
    source_ids: List[str] = field(default_factory=list)


@dataclass
class Report:
    """OSINT-rapport"""
    # Grundläggande metadata
    id: str
    project_id: str
    report_type: ReportType
    title: str

    # Författare och datum
    author: str
    organization: str = "Länsstyrelsen Västra Götaland"
    created_at: datetime = field(default_factory=datetime.now)
    classification: str = "Offentlig"  # Sekretessnivå
    case_number: Optional[str] = None

    # Inledning
    purpose: str = ""
    scope: Dict[str, str] = field(default_factory=dict)  # Avgränsningar
    background: str = ""

    # Metod
    data_collection_period: Optional[str] = None
    primary_sources: List[str] = field(default_factory=list)
    tools_used: List[str] = field(default_factory=list)
    analysis_methods: List[str] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)

    # Resultat
    findings: Dict[str, str] = field(default_factory=dict)  # Tema -> Huvudfynd

    # Analys
    key_insights: List[str] = field(default_factory=list)

    # Tidslinje
    timeline: List[TimelineEvent] = field(default_factory=list)

    # Aktörer
    actors: List[Actor] = field(default_factory=list)

    # Bedömning
    conclusions: List[Conclusion] = field(default_factory=list)
    alternative_hypotheses: List[AlternativeHypothesis] = field(default_factory=list)

    # Rekommendationer
    recommendations: List[Recommendation] = field(default_factory=list)
    continued_monitoring: List[str] = field(default_factory=list)

    # Sammanfattning (skrivs sist)
    executive_summary: str = ""

    # Bilagor
    appendices: Dict[str, str] = field(default_factory=dict)

    def to_markdown(self) -> str:
        """Generera Markdown-version av rapporten"""
        md = f"""# UNDERRÄTTELSERAPPORT

**Titel:** {self.title}

**Upprättad av:** {self.author}

**Datum:** {self.created_at.strftime('%Y-%m-%d')}

**Sekretess:** {self.classification}

**Ärendenummer:** {self.case_number or 'N/A'}

---

## SAMMANFATTNING

{self.executive_summary}

---

## 1. INLEDNING

### 1.1 Syfte
{self.purpose}

### 1.2 Avgränsning
"""
        for key, value in self.scope.items():
            md += f"**{key}:** {value}\n"

        md += f"\n### 1.3 Bakgrund\n{self.background}\n\n---\n\n"

        # Metod
        md += "## 2. METOD\n\n"
        if self.primary_sources:
            md += "**Primära källor:**\n"
            for source in self.primary_sources:
                md += f"- {source}\n"

        if self.tools_used:
            md += "\n**Verktyg och tekniker:**\n"
            for tool in self.tools_used:
                md += f"- {tool}\n"

        if self.limitations:
            md += "\n**Begränsningar:**\n"
            for limitation in self.limitations:
                md += f"- {limitation}\n"

        md += "\n---\n\n"

        # Resultat
        md += "## 3. RESULTAT\n\n"
        for theme, finding in self.findings.items():
            md += f"### 3.{list(self.findings.keys()).index(theme) + 1} {theme}\n\n"
            md += f"{finding}\n\n"

        # Tidslinje
        if self.timeline:
            md += "## 4. TIDSLINJE\n\n"
            for event in sorted(self.timeline, key=lambda e: e.date):
                conf = f" (Konfidensgrad: {event.confidence.value})" if event.confidence else ""
                md += f"**{event.date.strftime('%Y-%m-%d')}:** {event.description}{conf}\n\n"

        # Aktörer
        if self.actors:
            md += "## 5. AKTUELLA AKTÖRER\n\n"
            for i, actor in enumerate(self.actors, 1):
                md += f"### 5.{i} {actor.name}\n\n"
                if actor.role:
                    md += f"**Roll/Position:** {actor.role}\n"
                if actor.location:
                    md += f"**Lokalisering:** {actor.location}\n"
                md += f"\n**Relevans:** {actor.relevance}\n\n"

        # Bedömning
        md += "## 6. BEDÖMNING\n\n"
        for i, conclusion in enumerate(self.conclusions, 1):
            md += f"### Slutsats {i}\n\n"
            md += f"{conclusion.statement}\n\n"
            md += f"**Konfidensgrad:** {conclusion.confidence.value}\n\n"
            if conclusion.rationale:
                md += f"**Motivering:** {conclusion.rationale}\n\n"

        # Rekommendationer
        if self.recommendations:
            md += "## 7. REKOMMENDATIONER\n\n"
            for priority in [1, 2, 3]:
                priority_recs = [r for r in self.recommendations if r.priority == priority]
                if priority_recs:
                    priority_name = {1: "Akut", 2: "Kortsiktig", 3: "Långsiktig"}[priority]
                    md += f"### Prioritet {priority} ({priority_name})\n\n"
                    for rec in priority_recs:
                        md += f"**{rec.title}**\n"
                        md += f"- Motivering: {rec.rationale}\n"
                        md += f"- Förslag till åtgärd: {rec.suggested_action}\n"
                        if rec.timeframe:
                            md += f"- Tidsram: {rec.timeframe}\n"
                        md += "\n"

        md += f"\n---\n\n**Rapportens slutdatum:** {self.created_at.strftime('%Y-%m-%d')}\n"
        md += f"**Ansvarig analytiker:** {self.author}\n"

        return md
