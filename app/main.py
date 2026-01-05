"""
OSINT Intelligence Platform
Huvudapplikation med guidat wizard-interface
"""
import streamlit as st
from datetime import datetime
import uuid
from pathlib import Path
import sys
import os

# Lägg till app-mappen till Python path
app_dir = Path(__file__).parent
if str(app_dir) not in sys.path:
    sys.path.insert(0, str(app_dir))

# Konfigurera sidan
st.set_page_config(
    page_title="OSINT Intelligence Platform",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import av interna moduler
try:
    from models.project import Project, ProjectStatus, AnalysisArea, PIR
    from backend.ai_assistant import OSINTAssistant
except ImportError as e:
    st.error(f"Import-fel: {e}")
    st.stop()


# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

def init_session_state():
    """Initiera session state"""
    if 'current_project' not in st.session_state:
        st.session_state.current_project = None
    if 'wizard_step' not in st.session_state:
        st.session_state.wizard_step = 0
    if 'projects' not in st.session_state:
        st.session_state.projects = []
    if 'ai_assistant' not in st.session_state:
        try:
            st.session_state.ai_assistant = OSINTAssistant()
        except ValueError:
            st.session_state.ai_assistant = None


# ============================================================================
# WIZARD STEPS
# ============================================================================

WIZARD_STEPS = [
    {
        "title": "Projektstart",
        "icon": "📋",
        "description": "Skapa nytt OSINT-projekt"
    },
    {
        "title": "Analysområde",
        "icon": "🎯",
        "description": "Definiera vad du vill undersöka"
    },
    {
        "title": "Informationsbehov",
        "icon": "❓",
        "description": "Specificera PIR (Priority Intelligence Requirements)"
    },
    {
        "title": "Källidentifiering",
        "icon": "🔍",
        "description": "AI föreslår relevanta källor"
    },
    {
        "title": "Datainsamling",
        "icon": "📥",
        "description": "Samla in data från källor"
    },
    {
        "title": "Källbedömning",
        "icon": "⚖️",
        "description": "Bedöm källor enligt A-F / 1-6 skalan"
    },
    {
        "title": "Analys",
        "icon": "🧠",
        "description": "Analysera insamlad data"
    },
    {
        "title": "Rapportering",
        "icon": "📄",
        "description": "Generera underrättelserapport"
    }
]


def render_wizard_progress():
    """Visa wizard-progress"""
    current_step = st.session_state.wizard_step

    cols = st.columns(len(WIZARD_STEPS))

    for i, step in enumerate(WIZARD_STEPS):
        with cols[i]:
            if i < current_step:
                st.markdown(f"### ✅ {step['icon']}")
                st.caption(step['title'])
            elif i == current_step:
                st.markdown(f"### 🔵 {step['icon']}")
                st.caption(f"**{step['title']}**")
            else:
                st.markdown(f"### ⚪ {step['icon']}")
                st.caption(step['title'])

    st.markdown("---")


def step_project_start():
    """Steg 1: Projektstart"""
    st.header("📋 Skapa nytt OSINT-projekt")

    st.markdown("""
    Välkommen till OSINT Intelligence Platform! Detta verktyg guidar dig stegvis
    genom hela OSINT-processen från planering till rapportering.

    Låt oss börja med att skapa ett nytt projekt.
    """)

    with st.form("project_form"):
        st.subheader("Projektinformation")

        col1, col2 = st.columns(2)

        with col1:
            project_name = st.text_input(
                "Projektnamn *",
                placeholder="T.ex. 'Miljöbrott Västra Götaland Q1 2025'"
            )

            analyst = st.text_input(
                "Analytiker *",
                placeholder="Ditt namn"
            )

        with col2:
            case_number = st.text_input(
                "Ärendenummer",
                placeholder="Om tillämpligt"
            )

            tags = st.text_input(
                "Taggar",
                placeholder="Separera med komma, t.ex. 'miljö, företag, Göteborg'"
            )

        description = st.text_area(
            "Projektbeskrivning *",
            placeholder="Beskriv kortfattat vad projektet handlar om...",
            height=100
        )

        submit = st.form_submit_button("Skapa projekt och fortsätt")

        if submit:
            if not project_name or not analyst or not description:
                st.error("Fyll i alla obligatoriska fält (markerade med *)")
            else:
                # Skapa nytt projekt
                project = Project(
                    id=str(uuid.uuid4()),
                    name=project_name,
                    description=description,
                    analyst=analyst,
                    case_number=case_number or None,
                    tags=[t.strip() for t in tags.split(',')] if tags else []
                )

                st.session_state.current_project = project
                st.session_state.projects.append(project)
                st.session_state.wizard_step = 1

                st.success(f"✅ Projekt '{project_name}' skapat!")
                st.rerun()


def step_analysis_area():
    """Steg 2: Definiera analysområde"""
    st.header("🎯 Definiera analysområde")

    project = st.session_state.current_project

    st.info(f"**Projekt:** {project.name}")

    st.markdown("""
    Vilket typ av undersökning ska genomföras? Detta hjälper verktyget att
    föreslå rätt typ av källor och analysmetoder.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Typ av analys")

        analysis_type = st.selectbox(
            "Välj analysområde",
            options=[
                "SOCMINT - Social Media Intelligence",
                "GEOINT - Geospatial Intelligence",
                "Företags- och ekonomisk analys",
                "Personanalys",
                "Händelseanalys",
                "Anpassat område"
            ]
        )

        geographic_scope_type = st.selectbox(
            "Geografisk avgränsning",
            options=["Kommun", "Län", "Region", "Nationell", "Internationell", "Ingen specifik"]
        )

        if geographic_scope_type in ["Kommun", "Län"]:
            geographic_code = st.text_input(
                f"{geographic_scope_type}kod",
                placeholder="T.ex. 1480 för Göteborg, 14 för Västra Götaland"
            )
        else:
            geographic_code = None

    with col2:
        st.subheader("Temporal avgränsning")

        time_scope = st.radio(
            "Tidsperiod",
            options=["Aktuell situation", "Specifik tidsperiod", "Historisk analys"]
        )

        if time_scope == "Specifik tidsperiod":
            col_start, col_end = st.columns(2)
            with col_start:
                time_start = st.date_input("Från datum")
            with col_end:
                time_end = st.date_input("Till datum")
        else:
            time_start = time_end = None

    col_back, col_next = st.columns([1, 4])

    with col_back:
        if st.button("← Tillbaka"):
            st.session_state.wizard_step = 0
            st.rerun()

    with col_next:
        if st.button("Nästa steg →", type="primary"):
            # Spara analysområde
            area_map = {
                "SOCMINT - Social Media Intelligence": AnalysisArea.SOCMINT,
                "GEOINT - Geospatial Intelligence": AnalysisArea.GEOINT,
                "Företags- och ekonomisk analys": AnalysisArea.OSINT,
                "Personanalys": AnalysisArea.OSINT,
                "Händelseanalys": AnalysisArea.OSINT,
                "Anpassat område": AnalysisArea.CUSTOM
            }

            project.analysis_area = area_map[analysis_type]
            project.geographic_scope = {
                "type": geographic_scope_type,
                "code": geographic_code
            } if geographic_code else {"type": geographic_scope_type}

            st.session_state.wizard_step = 2
            st.rerun()


def step_intelligence_requirements():
    """Steg 3: Definiera informationsbehov (PIR)"""
    st.header("❓ Priority Intelligence Requirements (PIR)")

    project = st.session_state.current_project

    st.info(f"**Projekt:** {project.name}")

    st.markdown("""
    PIR (Priority Intelligence Requirements) definierar vilken information du behöver samla in.
    Detta är det viktigaste steget - ju tydligare dina frågor är, desto bättre blir resultatet.
    """)

    with st.form("pir_form"):
        st.subheader("Primärt informationsbehov")
        st.caption("Den huvudsakliga frågan du vill få svar på")

        primary_question = st.text_area(
            "Primär frågeställning *",
            placeholder="T.ex. 'Vilka företag i Västra Götaland är involverade i olaglig miljöhantering?'",
            height=100
        )

        st.subheader("Sekundära frågeställningar")
        st.caption("Stödfrågor som hjälper dig svara på den primära frågan")

        num_secondary = st.number_input(
            "Antal sekundära frågor",
            min_value=0,
            max_value=5,
            value=2
        )

        secondary_questions = []
        for i in range(num_secondary):
            q = st.text_area(
                f"Sekundär fråga {i+1}",
                key=f"secondary_{i}",
                placeholder=f"T.ex. 'Vilka geografiska områden är mest drabbade?'",
                height=70
            )
            if q:
                secondary_questions.append(q)

        st.subheader("Ytterligare avgränsningar")

        col1, col2 = st.columns(2)

        with col1:
            timeframe = st.text_input(
                "Tidsram",
                placeholder="T.ex. 'Januari 2024 - Mars 2025'"
            )

        with col2:
            exclusions = st.text_input(
                "Uteslutningar",
                placeholder="T.ex. 'Ej privata hushåll'"
            )

        col_back, col_submit = st.columns([1, 4])

        with col_back:
            back = st.form_submit_button("← Tillbaka")

        with col_submit:
            submit = st.form_submit_button("Spara och fortsätt →", type="primary")

        if back:
            st.session_state.wizard_step = 1
            st.rerun()

        if submit:
            if not primary_question:
                st.error("Du måste ange en primär frågeställning")
            else:
                # Spara PIR
                pir = PIR(
                    primary_question=primary_question,
                    secondary_questions=secondary_questions,
                    timeframe=timeframe or None,
                    geographic_focus=project.geographic_scope.get('code') if project.geographic_scope else None,
                    exclusions=exclusions or None
                )

                project.pir = pir
                project.status = ProjectStatus.COLLECTION

                st.success("✅ Informationsbehov definierat!")
                st.session_state.wizard_step = 3
                st.rerun()


def step_source_identification():
    """Steg 4: Källidentifiering med AI-assistans"""
    st.header("🔍 Källidentifiering")

    project = st.session_state.current_project

    st.info(f"**Projekt:** {project.name}")

    st.markdown("""
    Baserat på ditt analysområde och informationsbehov kommer AI-assistenten
    att föreslå relevanta OSINT-källor att använda.
    """)

    # Visa PIR
    with st.expander("📋 Ditt informationsbehov (PIR)", expanded=False):
        if project.pir:
            st.markdown(f"**Primär fråga:** {project.pir.primary_question}")
            if project.pir.secondary_questions:
                st.markdown("**Sekundära frågor:**")
                for q in project.pir.secondary_questions:
                    st.markdown(f"- {q}")

    # AI-förslag
    if st.session_state.ai_assistant:
        if st.button("🤖 Be AI föreslå källor", type="primary"):
            with st.spinner("AI analyserar ditt informationsbehov..."):
                try:
                    suggestions = st.session_state.ai_assistant.suggest_sources(
                        analysis_area=project.analysis_area.value if project.analysis_area else "OSINT",
                        pir=project.pir.primary_question if project.pir else "",
                        geographic_focus=project.geographic_scope.get('code') if project.geographic_scope else None
                    )

                    st.session_state.source_suggestions = suggestions
                    st.success("✅ Källor identifierade!")
                except Exception as e:
                    st.error(f"Fel vid AI-analys: {e}")

        # Visa förslag
        if 'source_suggestions' in st.session_state:
            st.subheader("Föreslagna källor")

            suggestions = st.session_state.source_suggestions

            if suggestions.get('parsed'):
                # Strukturerade förslag
                for category, sources in suggestions.items():
                    if category not in ['parsed', 'raw_response']:
                        with st.expander(f"📁 {category}"):
                            for source in sources:
                                st.markdown(f"**{source.get('name', 'Okänd källa')}**")
                                st.caption(source.get('description', ''))
                                st.caption(f"Tillförlitlighet: {source.get('reliability', 'F')}")
            else:
                # Rå text-svar
                st.markdown(suggestions.get('raw_response', ''))

    else:
        st.warning("⚠️ AI-assistent ej tillgänglig. Konfigurera ANTHROPIC_API_KEY i config/config.yaml")

    # Manuell källidentifiering
    st.subheader("Lägg till källor manuellt")

    with st.form("add_source_form"):
        source_name = st.text_input("Källnamn")
        source_type = st.selectbox(
            "Typ av källa",
            ["Social Media", "Offentligt register", "Nyhetsmedier", "Geospatial", "Övrigt"]
        )

        add_source = st.form_submit_button("Lägg till källa")

        if add_source and source_name:
            if source_name not in project.identified_sources:
                project.identified_sources.append(source_name)
                st.success(f"✅ Källa '{source_name}' tillagd")
                st.rerun()

    # Visa valda källor
    if project.identified_sources:
        st.subheader("Valda källor")
        for source in project.identified_sources:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"- {source}")
            with col2:
                if st.button("🗑️", key=f"remove_{source}"):
                    project.identified_sources.remove(source)
                    st.rerun()

    # Navigation
    col_back, col_next = st.columns([1, 4])

    with col_back:
        if st.button("← Tillbaka"):
            st.session_state.wizard_step = 2
            st.rerun()

    with col_next:
        if st.button("Nästa steg →", type="primary"):
            if not project.identified_sources:
                st.warning("Lägg till minst en källa innan du fortsätter")
            else:
                st.session_state.wizard_step = 4
                st.rerun()


def step_data_collection():
    """Steg 5: Datainsamling"""
    st.header("📥 Datainsamling")

    project = st.session_state.current_project

    st.info(f"**Projekt:** {project.name}")

    st.markdown("""
    Nu är det dags att samla in data från de identifierade källorna.

    **OBS:** Denna funktion är under utveckling. För tillfället kan du lägga till
    data manuellt eller förbereda för automatisk insamling.
    """)

    # Visa källor
    st.subheader("Dina källor")
    for source in project.identified_sources:
        st.markdown(f"- {source}")

    st.markdown("---")

    st.subheader("Kommande funktioner")

    st.markdown("""
    - 🔄 Automatisk datainsamling från API:er
    - 🌐 Webskrapning med konfigurerbara scrapers
    - 📱 Social media-övervak ning (Twitter/X, Telegram, Facebook)
    - 📊 Integration med svenska offentliga register (SCB, Bolagsverket)
    - 📸 Metadata-analys från bilder och dokument
    - 📰 RSS-bevakning och nyhetssamling
    """)

    # Placeholder för framtida funktionalitet
    st.info("💡 För närvarande: Fortsätt till nästa steg för att simulera processen")

    # Navigation
    col_back, col_next = st.columns([1, 4])

    with col_back:
        if st.button("← Tillbaka"):
            st.session_state.wizard_step = 3
            st.rerun()

    with col_next:
        if st.button("Nästa steg →", type="primary"):
            st.session_state.wizard_step = 5
            st.rerun()


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Huvudapplikation"""
    init_session_state()

    # Sidebar
    with st.sidebar:
        st.title("🔍 OSINT Platform")
        st.markdown("**Länsstyrelsen Västra Götaland**")
        st.markdown("---")

        if st.session_state.current_project:
            st.subheader("Aktivt projekt")
            st.write(f"**{st.session_state.current_project.name}**")
            st.caption(f"Status: {st.session_state.current_project.status.value}")

            if st.button("📁 Avsluta projekt"):
                st.session_state.current_project = None
                st.session_state.wizard_step = 0
                st.rerun()

            st.markdown("---")

        # Projektshistorik
        if st.session_state.projects:
            st.subheader("Tidigare projekt")
            for proj in st.session_state.projects[-5:]:
                st.caption(f"📋 {proj.name}")

        st.markdown("---")
        st.caption("Version 0.1.0 (MVP)")

    # Main content area
    if st.session_state.current_project is None:
        # Startskärm
        st.title("🔍 OSINT Intelligence Platform")
        st.subheader("Välkommen till din OSINT-assistent")

        st.markdown("""
        Detta verktyg guidar dig stegvis genom hela OSINT-processen:

        1. **Projektstart** - Skapa nytt OSINT-projekt
        2. **Analysområde** - Definiera vad du vill undersöka
        3. **Informationsbehov** - Specificera PIR (Priority Intelligence Requirements)
        4. **Källidentifiering** - AI föreslår relevanta källor
        5. **Datainsamling** - Samla in data automatiskt eller manuellt
        6. **Källbedömning** - Bedöm källor enligt A-F / 1-6 skalan
        7. **Analys** - Analysera data med strukturerade metoder
        8. **Rapportering** - Generera professionell underrättelserapport

        """)

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("🆕 Skapa nytt projekt", type="primary", use_container_width=True):
                # Skapa ett temporärt projekt för att starta wizarden
                temp_project = Project(
                    id=str(uuid.uuid4()),
                    name="Nytt projekt",
                    description="",
                    analyst=""
                )
                st.session_state.current_project = temp_project
                st.session_state.wizard_step = 0
                st.rerun()

        with col2:
            st.button("📂 Öppna projekt", use_container_width=True, disabled=True)

        with col3:
            st.button("📚 Dokumentation", use_container_width=True, disabled=True)

    else:
        # Wizard mode
        render_wizard_progress()

        # Rendera aktuellt steg
        step = st.session_state.wizard_step

        if step == 0:
            step_project_start()
        elif step == 1:
            step_analysis_area()
        elif step == 2:
            step_intelligence_requirements()
        elif step == 3:
            step_source_identification()
        elif step == 4:
            step_data_collection()
        elif step == 5:
            st.info("🚧 Steg 6-8 under utveckling")
            st.markdown("Källbedömning, analys och rapportering implementeras i nästa fas.")

            if st.button("← Tillbaka"):
                st.session_state.wizard_step = 4
                st.rerun()


if __name__ == "__main__":
    main()
