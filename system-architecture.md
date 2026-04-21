# System Architecture Diagram

## Autism Care Support System - Layered Architecture

### How to Generate the Diagram:

1. Go to: https://mermaid.live/
2. Copy the code below and paste it into the editor
3. The diagram will auto-generate
4. Click "Download PNG" or "Download SVG" to save

---

## Mermaid Code:

```mermaid
graph TB
    subgraph PL["<b>PRESENTATION LAYER</b><br/>User-facing interfaces — web browser"]
        LP[Login page<br/><i>Auth entry point</i>]
        RP[Register page<br/><i>New user signup</i>]
        CI[Chat interface<br/><i>Session + history</i>]
        AD[Admin dashboard<br/><i>Manage & monitor</i>]
    end

    subgraph NL["<b>NETWORK LAYER</b><br/>Communication protocols and security"]
        REST[REST API HTTPS]
        JWT[JWT Authentication]
        FLASK_R[Flask REST routing]
    end

    subgraph AL["<b>APPLICATION LAYER</b><br/>Backend logic, AI processing — Flask Python 3.9+"]
        REACT[React.js<br/><i>Web dashboard</i>]
        FLASK_B[Flask backend<br/><i>API + logic</i>]
        AI[AI / NLP module<br/><i>SentenceTransformer<br/>all-MiniLM-L6-v2</i>]
    end

    subgraph DL["<b>DATA LAYER</b><br/>Persistent storage and knowledge base"]
        UT[Users table<br/><i>SQLite</i>]
        ST[Sessions table<br/><i>SQLite</i>]
        CT[Conversations table<br/><i>SQLite</i>]
        DS[Dataset<br/><i>JSON intents</i>]
    end

    subgraph UL["<b>USER LAYER</b>"]
        PC[Parent / Caregiver]
        ADMIN[Admin]
    end

    %% Connections
    PC --> LP
    PC --> RP
    PC --> CI
    ADMIN --> AD
    
    LP --> REST
    RP --> REST
    CI --> REST
    AD --> REST
    
    REST --> JWT
    JWT --> FLASK_R
    FLASK_R --> REACT
    FLASK_R --> FLASK_B
    FLASK_B --> AI
    
    REACT --> UT
    FLASK_B --> UT
    FLASK_B --> ST
    FLASK_B --> CT
    AI --> DS
    
    %% Styling
    classDef presentation fill:#d4f1d4,stroke:#2d5016,stroke-width:2px
    classDef network fill:#d4e4f7,stroke:#1e3a5f,stroke-width:2px
    classDef application fill:#e8dff5,stroke:#4a1e7a,stroke-width:2px
    classDef data fill:#f5e6d3,stroke:#8b4513,stroke-width:2px
    classDef user fill:#f0f0f0,stroke:#333,stroke-width:2px
    classDef aiHighlight fill:#ffd699,stroke:#cc6600,stroke-width:3px
    
    class LP,RP,CI,AD presentation
    class REST,JWT,FLASK_R network
    class REACT,FLASK_B application
    class AI aiHighlight
    class UT,ST,CT,DS data
    class PC,ADMIN user
```

---

## Alternative: Simplified Box Diagram

```mermaid
flowchart TB
    subgraph Users["👥 USER LAYER"]
        Parent["Parent/Caregiver"]
        Admin["Admin"]
    end
    
    subgraph Presentation["🖥️ PRESENTATION LAYER<br/><i>User-facing interfaces — web browser</i>"]
        direction LR
        Login["Login page<br/>Auth entry point"]
        Register["Register page<br/>New user signup"]
        Chat["Chat interface<br/>Session + history"]
        Dashboard["Admin dashboard<br/>Manage & monitor"]
    end
    
    subgraph Network["🔒 NETWORK LAYER<br/><i>Communication protocols and security</i>"]
        direction LR
        API["REST API<br/>HTTPS"]
        Auth["JWT<br/>Authentication"]
        Routing["Flask REST<br/>routing"]
    end
    
    subgraph Application["⚙️ APPLICATION LAYER<br/><i>Backend logic, AI processing — Flask Python 3.9+</i>"]
        direction LR
        ReactJS["React.js<br/>Web dashboard"]
        FlaskAPI["Flask backend<br/>API + logic"]
        AIModule["🤖 AI/NLP module<br/>SentenceTransformer<br/>all-MiniLM-L6-v2"]
    end
    
    subgraph Data["💾 DATA LAYER<br/><i>Persistent storage and knowledge base</i>"]
        direction LR
        UsersDB["Users table<br/>SQLite"]
        SessionsDB["Sessions table<br/>SQLite"]
        ConversationsDB["Conversations table<br/>SQLite"]
        Dataset["Dataset<br/>JSON intents"]
    end
    
    Users -->|HTTP/HTTPS| Presentation
    Presentation -->|HTTP/HTTPS| Network
    Network --> Application
    Application --> Data
    
    style AIModule fill:#ffd699,stroke:#cc6600,stroke-width:3px
    style Presentation fill:#d4f1d4,stroke:#2d5016,stroke-width:2px
    style Network fill:#d4e4f7,stroke:#1e3a5f,stroke-width:2px
    style Application fill:#e8dff5,stroke:#4a1e7a,stroke-width:2px
    style Data fill:#f5e6d3,stroke:#8b4513,stroke-width:2px
```

---

## Alternative: Draw.io Instructions

If you prefer to create it in Draw.io (https://app.diagrams.net/):

### Layer 1 - Presentation Layer (Light Green)
- Rectangle with rounded corners
- Title: "PRESENTATION LAYER"
- Subtitle: "User-facing interfaces — web browser"
- 4 boxes inside:
  - Login page (Auth entry point)
  - Register page (New user signup)
  - Chat interface (Session + history)
  - Admin dashboard (Manage & monitor)

### Layer 2 - Network Layer (Light Blue)
- Rectangle with rounded corners
- Title: "NETWORK LAYER"
- Subtitle: "Communication protocols and security"
- 3 boxes inside:
  - REST API (HTTPS)
  - JWT Authentication
  - Flask REST routing

### Layer 3 - Application Layer (Light Purple)
- Rectangle with rounded corners
- Title: "APPLICATION LAYER"
- Subtitle: "Backend logic, AI processing — Flask (Python 3.9+)"
- 3 boxes inside:
  - React.js (Web dashboard)
  - Flask backend (API + logic)
  - **AI / NLP module** (SentenceTransformer all-MiniLM-L6-v2) - **HIGHLIGHT IN ORANGE**

### Layer 4 - Data Layer (Light Brown/Beige)
- Rectangle with rounded corners
- Title: "DATA LAYER"
- Subtitle: "Persistent storage and knowledge base"
- 4 boxes inside:
  - Users table (SQLite)
  - Sessions table (SQLite)
  - Conversations table (SQLite)
  - Dataset (JSON - intents)

### Layer 5 - User Layer (Light Gray)
- Rectangle at the bottom
- Title: "USER LAYER"
- 2 boxes inside:
  - Parent / Caregiver
  - Admin

### Arrows:
- Draw arrows from User Layer → Presentation Layer (labeled "HTTP/HTTPS")
- Draw arrows from Presentation → Network → Application → Data

---

## Quick Online Tools:

1. **Mermaid Live Editor**: https://mermaid.live/ (paste the code above)
2. **Draw.io**: https://app.diagrams.net/ (follow the instructions above)
3. **Lucidchart**: https://www.lucidchart.com/ (similar to Draw.io)

The Mermaid code will generate a professional diagram automatically!
