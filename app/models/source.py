"""
Datamodeller för källor och källbedömning
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, List
from enum import Enum


class Reliability(Enum):
    """Tillförlitlighet (A-F skala)"""
    A = "Helt tillförlitlig"
    B = "Vanligtvis tillförlitlig"
    C = "Ganska tillförlitlig"
    D = "Vanligtvis inte tillförlitlig"
    E = "Otillförlitlig"
    F = "Kan inte bedömas"


class Credibility(Enum):
    """Trovärdighet (1-6 skala)"""
    ONE = "Bekräftad av andra källor"
    TWO = "Trolig"
    THREE = "Möjlig"
    FOUR = "Tveksam"
    FIVE = "Osannolik"
    SIX = "Kan inte bedömas"


class SourceType(Enum):
    """Källtyp"""
    SOCIAL_MEDIA = "social_media"
    PUBLIC_RECORD = "public_records"
    NEWS_MEDIA = "news_media"
    METADATA = "metadata"
    WEB_SCRAPE = "web_scrape"
    API = "api"
    MANUAL = "manual"
    OTHER = "other"


@dataclass
class SourceAssessment:
    """Källbedömning"""
    reliability: Reliability
    credibility: Credibility
    assessed_by: str  # Analytiker eller "AI"
    assessed_at: datetime = field(default_factory=datetime.now)
    rationale: Optional[str] = None  # Motivering för bedömningen
    ai_suggested: bool = False


@dataclass
class Source:
    """Datakälla"""
    id: str
    name: str
    url: Optional[str] = None
    source_type: Optional[SourceType] = None

    # Källbedömning
    assessment: Optional[SourceAssessment] = None

    # Metadata
    description: Optional[str] = None
    collected_at: datetime = field(default_factory=datetime.now)
    collector_method: Optional[str] = None  # Hur data samlades in

    # Arkivering
    archived: bool = False
    archive_url: Optional[str] = None  # t.ex. Wayback Machine

    # Projektkoppling
    project_id: str = ""

    # Data
    data: Optional[Dict] = None  # Insamlad rådata

    # Verifiering
    verified: bool = False
    verified_by: Optional[str] = None
    verification_date: Optional[datetime] = None
    cross_references: List[str] = field(default_factory=list)  # IDs till andra källor

    def get_rating_code(self) -> str:
        """Returnera källbedömning som kod, t.ex. 'A1' eller 'B2'"""
        if not self.assessment:
            return "F6"

        reliability_letter = self.assessment.reliability.name
        credibility_number = {
            'ONE': '1', 'TWO': '2', 'THREE': '3',
            'FOUR': '4', 'FIVE': '5', 'SIX': '6'
        }[self.assessment.credibility.name]

        return f"{reliability_letter}{credibility_number}"

    def to_dict(self) -> Dict:
        """Konvertera till dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'url': self.url,
            'source_type': self.source_type.value if self.source_type else None,
            'description': self.description,
            'collected_at': self.collected_at.isoformat(),
            'project_id': self.project_id,
            'verified': self.verified,
            'archived': self.archived,
            'archive_url': self.archive_url,
        }


@dataclass
class CollectedData:
    """Insamlad data från en källa"""
    id: str
    source_id: str
    project_id: str

    # Data
    content: str  # Huvudinnehåll
    metadata: Dict = field(default_factory=dict)

    # Temporal
    collected_at: datetime = field(default_factory=datetime.now)
    content_date: Optional[datetime] = None  # När innehållet publicerades

    # Analys
    tags: List[str] = field(default_factory=list)
    notes: Optional[str] = None

    # Verifiering
    verified: bool = False
    confidence: Optional[str] = None  # "Troligt", "Möjligt", etc.
