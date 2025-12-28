"""
Contextual Slang Translator - Advanced NLP Module
Translates English phrases to Bengaluru tech-bro slang with intelligent pattern matching
"""

from typing import Dict, List, Tuple
import random
import re


class SlangTranslator:
    """
    Advanced translator with pattern matching, word replacement, and persona-specific styles
    """
    
    def __init__(self):
        # Comprehensive word-level replacements
        self.word_replacements = {
            # Greetings & Expressions
            "hello": "namaskara", "hi": "hey maga", "hey": "ey macha",
            "bye": "hogi banni", "goodbye": "matte sigona", "thanks": "dhanyavada",
            "thank you": "thanks guru", "please": "dayavittu", "sorry": "sorry macha",
            "yes": "houdu", "no": "illa", "okay": "sari", "ok": "sari guru",
            "sure": "definitely maga", "maybe": "nodona", "probably": "probably guru",
            
            # Emotions & Reactions
            "awesome": "sakkath", "great": "mass", "excellent": "super hit",
            "amazing": "mind-blowing", "wonderful": "sakkath chennaagide",
            "good": "chennagi", "bad": "bekagilla", "terrible": "worst case",
            "nice": "neat", "cool": "cool maga", "fantastic": "fantastic guru",
            "beautiful": "sakkath beautiful", "ugly": "not great looking",
            "happy": "khushi", "sad": "sad feel", "angry": "kopada",
            "excited": "super excited", "bored": "bore aagide", "tired": "tired aagide",
            "confused": "confuse aagide", "surprised": "shock aaytu",
            "worried": "tension aagide", "relaxed": "chill aagide",
            "love": "ishta", "hate": "ishta illa", "like": "ishta",
            
            # Food & Drinks
            "food": "oota", "lunch": "madhyahna oota", "dinner": "raatri oota",
            "breakfast": "tiffin", "snack": "tindi", "meal": "oota",
            "coffee": "filter kaapi", "tea": "chai", "water": "neeru",
            "rice": "anna", "bread": "bread-u", "curry": "saaru",
            "spicy": "khara", "sweet": "sihi", "sour": "huLi",
            "restaurant": "hotel", "cafe": "coffee shop", "bar": "bar-u",
            "hungry": "hasivu", "thirsty": "neeru beku",
            "delicious": "sakkath ruchikarada", "tasty": "chennagide",
            
            # Traffic & Transport
            "traffic": "traffic jam", "stuck": "stuck aagide", "jam": "jam aagide",
            "late": "late aagide", "delayed": "delay aagide", "early": "bega bandhe",
            "road": "road-u", "signal": "signal-u", "junction": "junction-u",
            "auto": "auto", "cab": "Ola/Uber", "taxi": "taxi",
            "bus": "bus-u", "metro": "Namma Metro", "train": "train-u",
            "bike": "bike-u", "car": "car-u", "vehicle": "gaadi",
            "drive": "drive maadu", "ride": "ride", "walk": "nadkondu hogu",
            "parking": "parking", "petrol": "petrol", "diesel": "diesel",
            
            # Work & Tech
            "work": "kelsa", "job": "job-u", "office": "office-u",
            "meeting": "meeting-u", "call": "call-u", "email": "mail-u",
            "project": "project-u", "deadline": "deadline-u", "task": "task-u",
            "boss": "boss-u", "manager": "manager-u", "colleague": "colleague-u",
            "team": "team-u", "client": "client-u", "customer": "customer-u",
            "code": "code-u", "bug": "bug-u", "error": "error-u",
            "deploy": "deploy maadu", "test": "test maadu", "review": "review maadu",
            "laptop": "laptop-u", "computer": "computer-u", "phone": "phone-u",
            "internet": "internet-u", "wifi": "wifi-u", "network": "network-u",
            "startup": "startup-u", "company": "company-u", "salary": "salary-u",
            
            # Places & Locations
            "home": "mane", "house": "mane", "room": "room-u",
            "shop": "angadi", "store": "store-u", "market": "market-u",
            "mall": "mall-u", "theater": "theater-u", "park": "park-u",
            "hospital": "hospital-u", "school": "school-u", "college": "college-u",
            "temple": "devasthana", "church": "church-u", "mosque": "masjid-u",
            "city": "city-u", "area": "area-u", "place": "jagaa",
            "here": "illi", "there": "alli", "where": "elli",
            
            # Time
            "today": "ivattu", "tomorrow": "naale", "yesterday": "ninne",
            "now": "eega", "later": "amele", "soon": "bega",
            "morning": "beLigge", "afternoon": "madhyahna", "evening": "saanje",
            "night": "raatri", "time": "time-u", "hour": "hour-u",
            "minute": "minute-u", "second": "second-u", "week": "week-u",
            "month": "month-u", "year": "year-u", "always": "yavaglu",
            "never": "yavaglu illa", "sometimes": "kelavu sala",
            
            # People & Relations
            "friend": "friend-u", "buddy": "macha", "bro": "maga",
            "dude": "guru", "man": "maga", "guy": "guy-u",
            "girl": "hudgi", "boy": "hudga", "person": "jana",
            "people": "janagalu", "family": "family-u", "mother": "amma",
            "father": "appa", "brother": "anna/tamma", "sister": "akka/tangi",
            
            # Actions
            "go": "hogu", "come": "baa", "see": "nodu", "look": "nodu",
            "eat": "tinnu", "drink": "kudi", "sleep": "malagU",
            "wake": "eLu", "sit": "kootko", "stand": "nillu",
            "run": "odu", "walk": "nadee", "stop": "nillu",
            "start": "shuru maadu", "finish": "mugisu", "wait": "taLi",
            "help": "help maadu", "give": "kodu", "take": "tago",
            "buy": "kharidi maadu", "sell": "maaru", "pay": "pay maadu",
            "call": "call maadu", "text": "message maadu", "send": "kalsu",
            "tell": "heLu", "ask": "keLu", "answer": "uttara kodu",
            "know": "gottu", "think": "yochne maadu", "understand": "arthaaytu",
            "want": "beku", "need": "beku", "have": "ide",
            "can": "aagatte", "will": "maadtini", "should": "maadbekU",
            
            # Quantities & Descriptions
            "big": "doddadu", "small": "chikkadu", "many": "tumba",
            "few": "swalpa", "more": "innashtu", "less": "kammi",
            "very": "tumba", "really": "nijvaglu", "too": "tumba",
            "much": "tumba", "little": "swalpa", "enough": "saaku",
            "all": "ella", "some": "kelavu", "any": "yaavudu",
            "fast": "bega", "slow": "nidhaanavaagi", "quick": "bega",
            "new": "hosa", "old": "haLe", "first": "modalu",
            "last": "kone", "next": "mundina", "other": "bere",
            
            # Questions
            "what": "enu", "why": "yaake", "how": "hege",
            "when": "yaavaaga", "who": "yaaru", "which": "yaavudu",
            
            # Money
            "money": "duddu", "rupees": "rupaayi", "expensive": "jaasti rate",
            "cheap": "kammi rate", "price": "rate", "cost": "cost-u",
            "free": "free-u", "discount": "discount-u", "bill": "bill-u"
        }
        
        # Phrase patterns for intelligent matching
        self.phrase_patterns = [
            # Greetings
            (r"how are you", "hEgidira? All good?"),
            (r"what's up", "enu vishaya maga?"),
            (r"good morning", "shubha beLigge!"),
            (r"good night", "shubha raatri!"),
            (r"nice to meet", "nimmannu bhetiyaadiddu khushi"),
            
            # Common expressions
            (r"i don't know", "nanage gotilla guru"),
            (r"i don't understand", "nanage arthaagilla macha"),
            (r"no problem", "problem illa maga"),
            (r"no worries", "tension illa guru"),
            (r"take care", "jagratha macha"),
            (r"see you", "matte sigona"),
            (r"let's go", "hogona baa"),
            (r"come on", "baa maga"),
            (r"hurry up", "bega maadu"),
            (r"wait a minute", "swalpa taLi"),
            (r"one second", "one sec guru"),
            (r"just a moment", "swalpa hold maadu"),
            
            # Questions
            (r"what happened", "enu aaytu maga?"),
            (r"what's wrong", "enu problem guru?"),
            (r"what do you mean", "enu heLtidira?"),
            (r"are you sure", "confirm-aa?"),
            (r"is it true", "nijvaa?"),
            (r"really\?", "nijvaa maga?"),
            (r"how much", "eshtu rate?"),
            (r"how long", "eshtu time?"),
            (r"where are you", "elli idira?"),
            (r"when will you", "yaavaaga bartira?"),
            
            # Responses
            (r"i agree", "houdu correct-u"),
            (r"i disagree", "nanage agree illa"),
            (r"that's right", "correct heLidri"),
            (r"that's wrong", "tappaaythu guru"),
            (r"exactly", "exactly maga!"),
            (r"absolutely", "100% correct"),
            (r"definitely", "definitely guru"),
            (r"of course", "obviously maga"),
            (r"i think so", "hange ansutte"),
            (r"i hope so", "hope maadtini"),
            
            # Feelings
            (r"i('m| am) happy", "nange khushi aagide"),
            (r"i('m| am) sad", "nange sad feel aagide"),
            (r"i('m| am) angry", "nange kopa bandide"),
            (r"i('m| am) tired", "nange tired aagide, need filter kaapi"),
            (r"i('m| am) hungry", "nange hasivu aagide, oota beku"),
            (r"i('m| am) bored", "bore aagide maga"),
            (r"i('m| am) excited", "super excited aagidini"),
            (r"i('m| am) confused", "confuse aagidini guru"),
            (r"i('m| am) busy", "busy idini maga, amele call maadtini"),
            (r"i('m| am) free", "free idini, enu plan?"),
            
            # Traffic specific
            (r"i('m| am| will be) (running )?late", "late aagide maga, traffic sakkath worse"),
            (r"stuck in traffic", "traffic-alli stuck aagidini, Silk Board effect"),
            (r"heavy traffic", "traffic sakkath heavy, bumper to bumper"),
            (r"traffic is bad", "traffic bekagilla, full jam"),
            (r"no traffic", "traffic illa, rare phenomenon!"),
            (r"reached safely", "safe-aagi reach aaytu"),
            (r"on my way", "barthidini maga, 10 mins"),
            (r"almost there", "almost reach aagide"),
            (r"leaving now", "eega hortidini"),
            
            # Work specific
            (r"in a meeting", "meeting-alli idini, amele call maadtini"),
            (r"working from home", "WFH today, traffic avoid"),
            (r"going to office", "office-ge hortidini"),
            (r"leaving office", "office-inda hortidini"),
            (r"deadline (is )?today", "deadline ivattu, tension mode ON"),
            (r"need to finish", "mugisbekU maga, urgent"),
            (r"taking a break", "break tagondu idini"),
            (r"back to work", "kelsa-ge vapas"),
            
            # Food specific
            (r"let's eat", "oota maadona baa"),
            (r"i('m| am) starving", "sakkath hasivu, oota beku urgent"),
            (r"food is ready", "oota ready aagide"),
            (r"order food", "food order maadona"),
            (r"let's get coffee", "filter kaapi kudiyona baa"),
            (r"need coffee", "kaapi beku maga, energy low"),
            (r"lunch time", "oota time aaytu"),
            (r"dinner time", "raatri oota time"),
            
            # Money specific
            (r"too expensive", "tumba jaasti rate guru, discount kodu"),
            (r"very cheap", "sakkath cheap, best deal"),
            (r"good deal", "sakkath deal maga"),
            (r"pay (the )?bill", "bill pay maadu"),
            (r"split (the )?bill", "bill split maadona"),
            (r"i('ll| will) pay", "naanu pay maadtini"),
            (r"no change", "change illa guru"),
            
            # Weather specific
            (r"it's (very )?hot", "sakkath bisilu, AC beku"),
            (r"it's (very )?cold", "tumba chali, sweater beku"),
            (r"it's raining", "maLe bartide, traffic 2x aagatte"),
            (r"nice weather", "weather sakkath, perfect for outing"),
            (r"bad weather", "weather bekagilla, mane-alli iru"),
            
            # General actions
            (r"call me", "nange call maadu"),
            (r"text me", "nange message maadu"),
            (r"send me", "nange kalsu"),
            (r"tell me", "nange heLu"),
            (r"show me", "nange torsU"),
            (r"help me", "nange help maadu maga"),
            (r"give me", "nange kodu"),
            (r"wait for me", "nanage taLi"),
            (r"come with me", "nanna jothe baa"),
            (r"follow me", "nanna follow maadu"),
            
            # Requests
            (r"can you", "neevu maadakke aagatte-aa"),
            (r"could you", "please maadtira"),
            (r"would you", "maadtira please"),
            (r"please help", "dayavittu help maadi"),
            (r"i need", "nange beku"),
            (r"i want", "nange beku"),
            
            # Opinions
            (r"i think", "nanna opinion-alli"),
            (r"i believe", "nange ansutte"),
            (r"in my opinion", "nanna opinion-alli"),
            (r"i feel like", "nange feel aagide"),
            (r"it seems like", "hange kansutte"),
            
            # Comparisons
            (r"better than", "idakinta better"),
            (r"worse than", "idakinta worse"),
            (r"same as", "same-e"),
            (r"different from", "different aagide"),
            (r"similar to", "similar aagide"),
        ]
        
        # Persona-specific suffixes and styles
        self.persona_styles = {
            "freshie": {
                "suffix": ["", "I think.", "Is that right?", "Hope that helps!"],
                "prefix": ["So, ", "I believe ", "From what I understand, ", ""],
                "tone": "polite and curious"
            },
            "techie": {
                "suffix": [" [Status: Translated]", " // End of translation", " | Processing complete.", ""],
                "prefix": ["Output: ", "Translation: ", "Result: ", ""],
                "tone": "technical and precise"
            },
            "local": {
                "suffix": [" maga!", " guru!", " boss!", " macha!", ""],
                "prefix": ["Ey ", "Macha, ", "Guru, ", "Boss, ", ""],
                "tone": "casual and friendly"
            }
        }
        
        # Bengaluru wisdom collection
        self.bengaluru_wisdom = [
            "In Bengaluru, 'just nearby' means 45 minutes in traffic",
            "Sakkath = Not just awesome, it's a way of life",
            "Bisi Bele Bath = Comfort food that fixes all problems",
            "Auto meter = Mythical device that never works",
            "Weather in Bengaluru = Perpetual spring with occasional monsoon chaos",
            "Silk Board = Where time goes to die",
            "Filter kaapi = The fuel that runs Bengaluru",
            "'5 minutes' in Bengaluru = Anywhere between 5 mins to 5 hours",
            "Namma Metro = The only thing that runs on time here",
            "Rain + Friday = Perfect storm for WFH excuse",
            "Auto driver's quote = Always multiply by 0.5 for fair price",
            "Bengaluru traffic has its own physics laws",
            "If Google Maps says 30 mins, add your age to it",
            "CTR dosa queue = Longer than startup funding rounds",
            "Koramangala = Where every second building is a startup"
        ]
    
    def translate_phrase(self, english_phrase: str, context: str = "general", persona: str = "local") -> str:
        """
        Advanced translation with pattern matching and word replacement
        
        Args:
            english_phrase: Input English phrase
            context: Context category (traffic, food, work, general)
            persona: Persona type (freshie, techie, local)
            
        Returns:
            Translated phrase in persona-specific style
        """
        phrase_lower = english_phrase.lower().strip()
        
        # Step 1: Check for exact phrase pattern matches
        for pattern, replacement in self.phrase_patterns:
            if re.search(pattern, phrase_lower, re.IGNORECASE):
                return self._apply_persona_style(replacement, persona)
        
        # Step 2: Word-by-word translation with context awareness
        translated = self._translate_words(english_phrase, persona)
        
        # Step 3: Apply persona-specific styling
        result = self._apply_persona_style(translated, persona)
        
        return result
    
    def _translate_words(self, phrase: str, persona: str) -> str:
        """
        Translate individual words while preserving sentence structure
        """
        words = phrase.split()
        translated_words = []
        i = 0
        
        while i < len(words):
            word = words[i].lower()
            # Remove punctuation for matching
            clean_word = re.sub(r'[^\w\s]', '', word)
            punctuation = word[len(clean_word):] if len(word) > len(clean_word) else ""
            
            # Check for two-word phrases first
            if i < len(words) - 1:
                two_word = f"{clean_word} {words[i+1].lower()}"
                two_word_clean = re.sub(r'[^\w\s]', '', two_word)
                if two_word_clean in self.word_replacements:
                    translated_words.append(self.word_replacements[two_word_clean] + punctuation)
                    i += 2
                    continue
            
            # Single word replacement
            if clean_word in self.word_replacements:
                replacement = self.word_replacements[clean_word]
                # Preserve original capitalization
                if word[0].isupper() and replacement:
                    replacement = replacement[0].upper() + replacement[1:]
                translated_words.append(replacement + punctuation)
            else:
                translated_words.append(words[i])
            
            i += 1
        
        return " ".join(translated_words)
    
    def _apply_persona_style(self, text: str, persona: str) -> str:
        """
        Apply persona-specific styling to translated text
        """
        style = self.persona_styles.get(persona, self.persona_styles["local"])
        
        # Don't double-add prefixes/suffixes if already present
        text = text.strip()
        
        # Add prefix (50% chance for variety)
        if random.random() > 0.5:
            prefix = random.choice(style["prefix"])
            if prefix and not text.startswith(prefix):
                text = prefix + text[0].lower() + text[1:] if text else text
        
        # Add suffix (50% chance for variety)
        if random.random() > 0.5:
            suffix = random.choice(style["suffix"])
            if suffix and not text.endswith(suffix.strip()):
                # Remove existing punctuation before adding suffix
                if text and text[-1] in '.!?':
                    text = text[:-1]
                text = text + suffix
        
        # Ensure proper ending
        if text and text[-1] not in '.!?':
            text += "."
        
        return text
    
    def get_contextual_response(self, situation: str, location: str = None) -> str:
        """
        Generate contextual slang response based on situation
        """
        situation_lower = situation.lower()
        
        context_responses = {
            "traffic": [
                f"Macha, stuck in stand-still traffic near {location or 'Silk Board'}, joining call on mobile",
                f"Bro, this traffic is sakkath bad at {location or 'Marathahalli'}",
                f"Traffic is next level near {location or 'Electronic City'}, ETA pushed by 1 hour",
                f"Stuck in bumper-to-bumper traffic at {location or 'Tin Factory'}, will dial in from auto"
            ],
            "food": [
                "Let's grab some bisi bele bath at CTR",
                "Time for filter kaapi break, no?",
                "Rameshwaram Cafe queue looks like IPO launch",
                "Corner House DBC calling my name maga"
            ],
            "work": [
                "Sprint planning is going to be epic today",
                "This production issue is giving me nightmares",
                "Code review feedback is brutal, need to refactor everything",
                "Standup at 10 AM, demo at 3 PM - packed day ahead"
            ],
            "general": [
                "Sakkath weather today, perfect for coding",
                "Bengaluru traffic has its own physics laws",
                "Auto driver quoted ₹200 for 2km - surge pricing activated",
                "Namma Metro is the only reliable thing in this city"
            ]
        }
        
        for key in ["traffic", "food", "work"]:
            if key in situation_lower:
                return random.choice(context_responses[key])
        
        return random.choice(context_responses["general"])
    
    def get_random_bengaluru_wisdom(self) -> str:
        """
        Return random Bengaluru survival wisdom
        """
        return random.choice(self.bengaluru_wisdom)
    
    def corporate_to_slang(self, corporate_phrase: str) -> str:
        """
        Convert corporate speak to Bengaluru tech slang
        """
        return self.translate_phrase(corporate_phrase, "work", "techie")