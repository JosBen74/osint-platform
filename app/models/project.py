"""
Datamodeller för OSINT-projekt
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Optional
from enum import Enum


class ProjectStatus(Enum):
    """Projektstatus"""
    PLANNING = "planering"
    COLLECTION = "insamling"
    ANALYSIS = "analys"
    REPORTING = "rapportering"
    COMPLETED = "avslutat"
    ARCHIVED = "arkiverat"


class AnalysisArea(Enum):
    """Analysområden"""
    SOCMINT = "social_media_intelligence"
    GEOINT = "geospatial_intelligence"
    OSINT = "open_source_intelligence"
    HUMINT = "human_intelligence"
    CUSTOM = "custom"


@dataclass
class PIR:
    """Priority Intelligence Requirements"""
    primary_question: str
    secondary_questions: List[str] = field(default_factory=list)
    timeframe: Optional[str] = None
    geographic_focus: Optional[str] = None
    exclusions: Optional[str] = None


@dataclass
class Project:
    """OSINT-projekt"""
    # Grundläggande information
    id: str
    name: str
    description: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    # Status
    status: ProjectStatus = ProjectStatus.PLANNING

    # Planering
    analysis_area: Optional[AnalysisArea] = None
    pir: Optional[PIR] = None

    # Geografisk avgränsning
    geographic_scope: Optional[Dict[str, str]] = None  # {"type": "municipality", "code": "1480"}

    # Temporal avgränsning
    time_start: Optional[datetime] = None
    time_end: Optional[datetime] = None

    # Källor och data
    identified_sources: List[str] = field(default_factory=list)
    collected_data: List[str] = field(default_factory=list)

    # Metadata
    analyst: Optional[str] = None
    organization: str = "Länsstyrelsen Västra Götaland"
    tags: List[str] = field(default_factory=list)

    # Referenser
    case_number: Optional[str] = None
    related_projects: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        """Konvertera till dictionary för databas-lagring"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'status': self.status.value,
            'analysis_area': self.analysis_area.value if self.analysis_area else None,
            'analyst': self.analyst,
            'organization': self.organization,
            'tags': ','.join(self.tags),
            'case_number': self.case_number,
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Project':
        """Skapa projekt från dictionary"""
        return cls(
            id=data['id'],
            name=data['name'],
            description=data['description'],
            created_at=datetime.fromisoformat(data['created_at']),
            updated_at=datetime.fromisoformat(data['updated_at']),
            status=ProjectStatus(data['status']),
            analysis_area=AnalysisArea(data['analysis_area']) if data.get('analysis_area') else None,
            analyst=data.get('analyst'),
            organization=data.get('organization', 'Länsstyrelsen Västra Götaland'),
            tags=data.get('tags', '').split(',') if data.get('tags') else [],
            case_number=data.get('case_number'),
        )
