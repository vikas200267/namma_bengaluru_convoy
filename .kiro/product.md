# Product Specification: Namma Bengaluru Survival Guide (NBSG)

## 1. Product Vision
A real-time, interactive dashboard that helps new engineers and visitors survive Bengaluru's unique ecosystem. It combines traffic logic, cultural translation, and "smart" food recommendations.

## 2. Core Features
### A. The "Silk Board" Risk Calculator (Real-world Problem Solver)
- **Logic:** Instead of just distance, calculate "Frustration Score".
- **Variables:**
  - Rain + Friday = 100% Risk (Code Red).
  - Crossing Silk Board/Tin Factory = +45 mins delay.
  - "Surge Pricing" simulation based on time of day (5 PM - 8 PM).

### B. The Contextual Slang Translator (NLP Module)
- **Input:** English phrase (e.g., "I will be late").
- **Output:** Local "Tech-Bro" slang (e.g., "Macha, stuck in stand-still traffic near EGL, joining call on mobile").
- **Nuance Dictionary:**
  - "Sakkath" = Awesome.
  - "Bisi Bele Bath" = Comfort food, not just rice.
  - "Dead End" = Not a road end, but a career state if you don't upskill.

### C. Smart Food Routing
- **Rule:** Suggest food places strictly based on "Auto-rickshaw accessibility".
- **Database:**
  - *CTR (Malleshwaram)*: Best Benne Dosa (Butter Dosa).
  - *Rameshwaram Cafe*: Good food but high crowd (Warning: "Queue looks like an IPO launch").
  - *Corner House*: For "Death by Chocolate" (DBC).

## 3. Tech Stack Requirements
- **Frontend:** Streamlit (for a professional, interactive dashboard).
- **Backend:** Python.
- **Data:** Use `random` and `datetime` libraries to simulate real-time API data (since we don't have paid API keys for the hackathon).
- **Vibe:** The UI should be witty, humorous, and tech-centric.

## 4. Advanced Technical Specifications (Real-Time & Proactive)

### A. Real-Time "Rain-Traffic" Correlation Engine
- **Source:** Use `open-meteo.com` API (Free, No Key required) to fetch live weather for Bengaluru coordinates (12.9716, 77.5946).
- **Logic:**
  - If `rain_intensity > 0`: Apply a **2.5x Multiplier** to all travel time estimates (The "Bengaluru Gridlock Law").
  - If `wind_speed > 15km/h`: Issue a "Tree Fall Alert" (Common issue in Indiranagar/Jayanagar).

### B. Proactive "Fare Justice" System
- **Algorithm:** Use the **Haversine Formula** to calculate the *exact* aerial distance between user-selected locations.
- **Fair Price Calculation:**
  - Base Fare: ₹30 (first 2km).
  - Rate: ₹15/km thereafter.
  - **Proactive Feature:** Compare "Fair Price" vs. "Surge Price" and tell the user: "If the auto guy asks for ₹200, he is scamming you by 40%."

### C. The "Safe Zone" Mapper
- **Visualization:** A visual map plotting "High Stress Zones" (Silk Board, ORR) vs "Chill Zones" (Cubbon Park).

## 5. UX Philosophy: The Persona Engine (Unique Selling Point)
The application must adapt its interface and logic based on the user's selected "Avatar."

### A. The Avatars
1.  **"The Freshie" (New to City):**
    -   **Tone:** Protective, guiding, simple English.
    -   **Priority:** Safety, Fair Fares, Famous Landmarks.
    -   **UI Color:** Calming Blue/Green.
2.  **"The Techie" (Startup Founder/Dev):**
    -   **Tone:** Cynical, uses tech jargon (e.g., "Traffic Latency: 500ms").
    -   **Priority:** WiFi speed, Coffee quality, Proximity to WeWork.
    -   **UI Color:** Cyberpunk Neon/Purple.
3.  **"The O.G." (Local Resident):**
    -   **Tone:** Sarcastic, uses Kannada slang naturally.
    -   **Priority:** Hidden gems, shortcuts through gullies, finding "Benne Dosa" that isn't on Instagram.
    -   **UI Color:** Deep Saffron/Red.

### B. Visual Design System (Simple but High-End)
-   **Style:** Glassmorphism (Translucent cards on a dark background).
-   **Layout:** No cluttered tables. Use "Insight Cards" – large numbers with witty captions.
-   **Input:** Minimalist. One slider for distance, one dropdown for location.