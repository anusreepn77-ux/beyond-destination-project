"""Rule-based helpers behind the 'Smart Tools' pages."""
import math
import re
from datetime import date

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
RAINY = {6, 7, 8, 9}

# ---------- Outfit recommendation ----------
BASE_TEMP = {
    "cool": (14, 22), "cold": (8, 16), "tropical": (26, 33), "humid": (22, 30), "moderate": (22, 30),
    "hill": (14, 24), "beach": (26, 33), "backwater": (25, 33), "forest": (20, 30),
    "waterfall": (22, 30), "plains": (24, 35)
}
ACTIVITY_WEAR = {
    "cool": "Light jacket, full-sleeve tops and comfortable walking shoes",
    "cold": "Winter jacket, warm sweaters, thermals and boots",
    "tropical": "Breathable cotton clothes, swimwear, hat and sunglasses",
    "humid": "Quick-dry clothes, breathable t-shirts and non-slip sandals",
    "moderate": "Comfortable cotton clothes and walking sneakers",
    "hill": "Comfortable trekking shoes and a windcheater",
    "beach": "Swimwear and a hat",
    "backwater": "Light cotton clothes and a cap for the boat ride",
    "forest": "Full-sleeve shirt, long trousers and trekking shoes",
    "waterfall": "Quick-dry clothes and sandals with a good grip",
    "plains": "Light cotton clothes"
}


def enrich_item(name):
    low = name.lower()
    if "winter jacket" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1544022613-e87ca75a784a?w=600&auto=format&fit=crop&q=80",
            "category": "Warm Outerwear",
            "desc": "Heavy insulated down jacket designed to block cold mountain winds, morning mist, and low temperatures."
        }
    if "sweater" in low or "thermal" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=600&auto=format&fit=crop&q=80",
            "category": "Knitwear & Layering",
            "desc": "Cozy woollen knit sweater or thermal base layer to trap body warmth comfortably during chilly spells."
        }
    if "cap" in low or "glove" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=600&auto=format&fit=crop&q=80",
            "category": "Cold Weather Gear",
            "desc": "Thick woollen beanie cap and knit gloves to prevent heat loss during high-altitude and early morning sightseeing."
        }
    if "boot" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80",
            "category": "Footwear",
            "desc": "Sturdy leather hiking boots with high-traction soles for steep trails, rocky viewpoints, and cold ground."
        }
    if "light jacket" in low or "windcheater" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=600&auto=format&fit=crop&q=80",
            "category": "Light Outerwear",
            "desc": "Lightweight windbreaker or stylish casual jacket ideal for wildlife safaris, evening breezes, and AC road trips."
        }
    if "cotton dress" in low or "dress" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=600&auto=format&fit=crop&q=80",
            "category": "Breathable Attire",
            "desc": "Breezy, lightweight cotton dress or airy resort outfit designed for hot days, sunshine, and houseboat cruises."
        }
    if "casual outfit" in low or "full-sleeve" in low or "cotton" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=600&auto=format&fit=crop&q=80",
            "category": "Everyday Outfit",
            "desc": "Versatile casual travel outfit with breathable fabrics, perfect for active daytime exploration and local markets."
        }
    if "walking shoes" in low or "sneaker" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=600&auto=format&fit=crop&q=80",
            "category": "Footwear",
            "desc": "Cushioned, supportive walking shoes to keep your feet fatigue-free across long sightseeing days."
        }
    if "sunglass" in low or "sunscreen" in low or "hat" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600&auto=format&fit=crop&q=80",
            "category": "Sun Protection",
            "desc": "UV400 protective shades and sun-care essentials to safeguard eyes and skin from strong tropical sunlight."
        }
    if "sandal" in low or "floater" in low or "flip" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1562273138-f46be4ebdf33?w=600&auto=format&fit=crop&q=80",
            "category": "Footwear",
            "desc": "Comfortable open-toe travel sandals with supportive straps, ideal for backwaters, beaches, and humid walks."
        }
    if "raincoat" in low or "poncho" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
            "category": "Rain Protection",
            "desc": "Hooded waterproof rain jacket to stay completely dry during sudden monsoon downpours and waterfall visits."
        }
    if "umbrella" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1514477917009-389c76a86b68?w=600&auto=format&fit=crop&q=80",
            "category": "Weather Shield",
            "desc": "Compact windproof travel umbrella for rain protection and shielding against intense midday heat."
        }
    if "quick-dry" in low:
        return {
            "title": name,
            "img": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600&auto=format&fit=crop&q=80",
            "category": "Activewear",
            "desc": "Breathable, fast-drying athletic fabric that wicks moisture rapidly during outdoor activities and humid weather."
        }
    return {
        "title": name,
        "img": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=600&auto=format&fit=crop&q=80",
        "category": "Travel Essential",
        "desc": "Recommended clothing item chosen for comfort and climate suitability on your travel itinerary."
    }


def outfit_for(dest, month):
    lo, hi = BASE_TEMP.get(dest.climate, (22, 30))
    rainy = month in RAINY
    is_winter = month in (11, 12, 1, 2)
    dest_name_low = dest.name.lower()
    is_munnar = "munnar" in dest_name_low
    is_thekkady = "thekkady" in dest_name_low
    is_alappuzha = "alappuzha" in dest_name_low or "marari" in dest_name_low or dest.climate in ("beach", "backwater")
    is_hill_or_cold = dest.climate in ("cool", "cold", "hill") or is_munnar or "wayanad" in dest_name_low

    if is_hill_or_cold and is_winter:
        lo, hi = lo - 6, hi - 4
    elif is_thekkady and is_winter:
        lo, hi = 15, 26
    elif is_alappuzha and month in (3, 4, 5):
        lo, hi = 25, 34

    items = []

    # 1. Munnar in December / Hill station in winter
    if (is_hill_or_cold and is_winter) or dest.climate == "cold":
        items = [
            "Winter jacket",
            "Sweaters / thermals",
            "Boots",
            "Woollen cap and gloves",
            "Comfortable walking shoes"
        ]
        climate_costume_name = "Winter & Mountain Jacket Ensemble"
        climate_costume_img = "https://images.unsplash.com/photo-1544022613-e87ca75a784a?w=600&auto=format&fit=crop&q=80"
        climate_costume_tag = "Cold Weather Protection"
        climate_costume_summary = "Insulated puffer jacket with thermal layering and boots designed for high altitude chill."
        climate_top = "Heavy insulated down jacket or fleece-lined winter coat"
        climate_bottom = "Thermal-lined jeans or fleece warm trousers"
        climate_shoes = "Sturdy high-traction leather hiking boots"
        climate_acc = "Woollen knit beanie cap and warm gloves"

    # 2. Thekkady in February / wildlife / forest destination
    elif is_thekkady or dest.climate == "forest":
        items = [
            "Light jacket for evenings & safaris",
            "Casual outfits and full-sleeve tops",
            "Comfortable walking shoes",
            "Sunglasses and sun protection"
        ]
        climate_costume_name = "Light Jacket & Safari Outfit"
        climate_costume_img = "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=600&auto=format&fit=crop&q=80"
        climate_costume_tag = "Safari & Evening Layering"
        climate_costume_summary = "Light jacket paired with casual walking outfit for forest boat safaris and cool evenings."
        climate_top = "Breathable casual jacket over neutral-toned cotton shirt"
        climate_bottom = "Comfortable cargo trousers or lightweight safari chinos"
        climate_shoes = "Cushioned walking shoes or light trail sneakers"
        climate_acc = "Polarized sunglasses, sun cap, and compact daypack"

    # 3. Alappuzha in April / coastal / backwaters in warm months
    elif is_alappuzha or dest.climate in ("tropical", "beach", "backwater"):
        items = [
            "Cotton dresses and breathable wear",
            "Sunglasses and sun hat",
            "Comfortable sandals",
            "Casual outfits and light trousers"
        ]
        climate_costume_name = "Breezy Cotton Dress & Coastal Wear"
        climate_costume_img = "https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=600&auto=format&fit=crop&q=80"
        climate_costume_tag = "Tropical & Resort Wear"
        climate_costume_summary = "Light, breathable cotton dresses and linen outfits perfect for sunny backwaters and beaches."
        climate_top = "Flowy cotton dress or breathable linen short-sleeve shirt"
        climate_bottom = "Light cotton trousers, linen shorts, or maxi skirt"
        climate_shoes = "Comfortable open-toe leather or waterproof sandals"
        climate_acc = "UV400 sunglasses, wide-brim sun hat, and sunscreen"

    else:
        items = [
            "Casual outfits and light trousers",
            "Comfortable walking shoes",
            "Light jacket for evenings",
            "Sunglasses and sun protection"
        ]
        climate_costume_name = "Light Casual Travel Layer"
        climate_costume_img = "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=600&auto=format&fit=crop&q=80"
        climate_costume_tag = "Everyday Sightseeing"
        climate_costume_summary = "Flexible daytime wear with an evening layer for smooth travel."
        climate_top = "Cotton t-shirt with a light casual jacket on standby"
        climate_bottom = "Stretch chinos or comfortable travel trousers"
        climate_shoes = "Walking sneakers or cushioned footwear"
        climate_acc = "Sunglasses, cap, and small shoulder bag"

    if rainy:
        items += ["Raincoat or compact umbrella", "Quick-dry clothes"]

    season = "Monsoon" if rainy else ("Winter" if is_winter else ("Summer" if month in (3, 4, 5) else "Dry season"))
    season_icon = "🌧️" if rainy else ("❄️" if is_winter and is_hill_or_cold else "☀️")
    enriched = [enrich_item(i) for i in items]

    costumes = [
        {
            "name": "Daytime Casual Explorer Outfit",
            "img": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=600&auto=format&fit=crop&q=80",
            "tag": "Casual Sightseeing",
            "summary": "Light, comfortable casual ensemble designed for active sightseeing, local walking, and photography.",
            "top": "Breathable cotton t-shirt, casual linen top, or polo",
            "bottom": "Comfortable cotton trousers, travel chinos, or safari pants",
            "shoes": "Cushioned walking shoes or sneakers",
            "accessories": "Sun hat, sunglasses, and day backpack"
        },
        {
            "name": climate_costume_name,
            "img": climate_costume_img,
            "tag": climate_costume_tag,
            "summary": climate_costume_summary,
            "top": climate_top,
            "bottom": climate_bottom,
            "shoes": climate_shoes,
            "accessories": climate_acc
        },
        {
            "name": "Kerala Traditional & Temple Costume",
            "img": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600&auto=format&fit=crop&q=80",
            "tag": "Cultural & Temple Wear",
            "summary": "Respectful traditional attire required when visiting Kerala temples, sacred shrines, and heritage centers.",
            "top": "Men: White/cream cotton shirt or Kurta; Women: Traditional Kasavu Saree or Salwar",
            "bottom": "Men: Traditional Kasavu Mundu (dhoti) or formal trousers; Women: Full-length Churidar or Saree",
            "shoes": "Easy slip-on sandals or floaters (must be removed before temple entrances)",
            "accessories": "Traditional shawl or dupatta covering shoulders"
        }
    ]

    return {
        "temp": f"{lo}°C - {hi}°C",
        "lo": lo,
        "hi": hi,
        "season": season,
        "season_icon": season_icon,
        "items": items,
        "enriched_items": enriched,
        "costumes": costumes
    }


# ---------- Best time to visit ----------
def best_time(dest):
    best, peak, out = set(dest.best_month_list), set(dest.peak_month_list), []
    for m in range(1, 13):
        weather = 90 if m in best else (45 if m in RAINY else 65)
        crowd = "Peak" if m in peak else "Off-season" if m in RAINY and m not in best else "Normal"
        score = weather - (10 if m in peak else 0)
        out.append({"month": MONTHS[m - 1], "score": score, "crowd": crowd,
                    "weather": "Ideal" if m in best else "Rainy" if m in RAINY else "Average"})
    top = [o["month"] for o in sorted(out, key=lambda x: -x["score"])[:3]]
    return out, top


# ---------- Distance / route ----------
def haversine(a, b):
    r = 6371
    p1, p2 = math.radians(a.latitude), math.radians(b.latitude)
    dphi, dl = p2 - p1, math.radians(b.longitude - a.longitude)
    h = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def plan_route(dests, travellers=2, days_each=2):
    """Order stops by nearest neighbour from the first one and cost the trip."""
    if not dests:
        return None
    left, route = list(dests[1:]), [dests[0]]
    while left:
        nxt = min(left, key=lambda d: haversine(route[-1], d))
        left.remove(nxt)
        route.append(nxt)
    legs, total_km, total_h = [], 0, 0
    for a, b in zip(route, route[1:]):
        km = round(haversine(a, b) * 1.35)  # road factor
        hrs = round(km / 40, 1)
        legs.append({"from": a, "to": b, "km": km, "hours": hrs})
        total_km += km
        total_h += hrs
    stay_food = sum(d.avg_daily_cost * days_each * travellers for d in route)
    transport = total_km * 14 * max(1, math.ceil(travellers / 4))
    return {"route": route, "legs": legs, "km": total_km, "hours": round(total_h, 1),
            "days": days_each * len(route), "budget": stay_food + transport,
            "stay_food": stay_food, "transport": transport}


# ---------- Cost optimiser ----------
def cost_options(dest, days, travellers):
    hotels = sorted(dest.hotels.all(), key=lambda h: h.price_per_night)
    rooms = math.ceil(travellers / 2)
    nights = max(days - 1, 1)
    picks = []
    if hotels:
        picks = [("Budget", hotels[0]), ("Standard", hotels[len(hotels) // 2]), ("Comfort", hotels[-1])]
    tiers = {"Budget": (300, 450, "Public bus / shared jeep"), "Standard": (800, 800, "Shared cab / auto"),
             "Comfort": (2200, 1400, "Private cab")}
    out = []
    for name, hotel in picks:
        transport, food, mode = tiers[name]
        stay = hotel.price_per_night * rooms * nights
        total = stay + transport * days + food * travellers * days
        out.append({"tier": name, "hotel": hotel, "mode": mode, "stay": stay, "transport": transport * days,
                    "food": food * travellers * days, "total": total})
    return out


# ---------- Sentiment (simple lexicon) ----------
POS = {"good", "great", "excellent", "amazing", "beautiful", "clean", "friendly", "love", "loved", "awesome", "peaceful",
       "stunning", "wonderful", "perfect", "best", "nice", "comfortable", "scenic", "fresh", "affordable", "recommended"}
NEG = {"bad", "dirty", "crowded", "expensive", "poor", "worst", "rude", "noisy", "boring", "overpriced", "slow",
       "unsafe", "disappointing", "terrible", "waste", "smelly", "difficult", "closed"}


def sentiment(text):
    words = re.findall(r"[a-z']+", text.lower())
    score = sum(w in POS for w in words) - sum(w in NEG for w in words)
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"


def keywords(texts):
    pos, neg = {}, {}
    for t in texts:
        for w in re.findall(r"[a-z']+", t.lower()):
            if w in POS:
                pos[w] = pos.get(w, 0) + 1
            elif w in NEG:
                neg[w] = neg.get(w, 0) + 1
    top = lambda d: sorted(d, key=d.get, reverse=True)[:5]
    return top(pos), top(neg)


# ---------- Documents ----------
def passport_status(expiry, travel_date):
    if not expiry:
        return None
    ref = travel_date or date.today()
    months = (expiry.year - ref.year) * 12 + expiry.month - ref.month
    if months < 0:
        return ("danger", "Your passport expires before the trip. Renew it first.")
    if months < 6:
        return ("warn", f"Passport valid for only {months} month(s) at travel time. Many countries need 6+ months.")
    return ("ok", f"Passport is valid for {months} months after travel starts.")


DOC_CHECKLIST = ["Government photo ID (Aadhaar / driving licence)", "Passport (international trips)", "Visa / e-visa",
                 "Train / flight / bus tickets", "Hotel booking confirmation", "Travel insurance papers",
                 "Emergency contact list", "Prescriptions and essential medicines", "Some cash + debit/credit card"]

# ---------- Safety ----------
EMERGENCY = [("All emergencies", "112"), ("Police", "100"), ("Ambulance", "108"), ("Fire", "101"),
             ("Tourist helpline", "1363"), ("Women helpline", "1091")]
SAFETY_TIPS = {
    "hill": ["Check road and weather conditions before driving at night.", "Carry warm clothes and a power bank."],
    "beach": ["Swim only in marked zones and obey lifeguard flags.", "Avoid the sea during red-flag days."],
    "backwater": ["Wear the life jacket on boats.", "Book houseboats from DTPC-approved operators."],
    "forest": ["Stay on marked trails and follow guides.", "Do not feed or approach wild animals."],
    "waterfall": ["Avoid slippery rocks near the edge.", "Stay out of the water in monsoon flood alerts."],
    "plains": ["Keep valuables out of sight.", "Use licensed taxis or app cabs."],
}

# ---------- Translator ----------
PHRASES = [
    ("Hello", {"ml": "നമസ്കാരം", "hi": "नमस्ते", "ta": "வணக்கம்"}),
    ("Thank you", {"ml": "നന്ദി", "hi": "धन्यवाद", "ta": "நன்றி"}),
    ("Yes / No", {"ml": "അതെ / അല്ല", "hi": "हाँ / नहीं", "ta": "ஆம் / இல்லை"}),
    ("How much is this?", {"ml": "ഇതിന് എത്രയാണ് വില?", "hi": "यह कितने का है?", "ta": "இது எவ்வளவு?"}),
    ("Too expensive", {"ml": "വില കൂടുതലാണ്", "hi": "यह बहुत महंगा है", "ta": "விலை அதிகம்"}),
    ("Water, please", {"ml": "കുറച്ച് വെള്ളം തരൂ", "hi": "कृपया पानी दीजिए", "ta": "தண்ணீர் கொடுங்கள்"}),
    ("I need vegetarian food", {"ml": "എനിക്ക് വെജിറ്റേറിയൻ ഭക്ഷണം വേണം", "hi": "मुझे शाकाहारी खाना चाहिए", "ta": "எனக்கு சைவ உணவு வேண்டும்"}),
    ("Where is the bus stop?", {"ml": "ബസ് സ്റ്റോപ്പ് എവിടെയാണ്?", "hi": "बस स्टॉप कहाँ है?", "ta": "பேருந்து நிறுத்தம் எங்கே?"}),
    ("Where is the toilet?", {"ml": "ശുചിമുറി എവിടെയാണ്?", "hi": "शौचालय कहाँ है?", "ta": "கழிப்பறை எங்கே?"}),
    ("Where is the hospital?", {"ml": "ആശുപത്രി എവിടെയാണ്?", "hi": "अस्पताल कहाँ है?", "ta": "மருத்துவமனை எங்கே?"}),
    ("Help!", {"ml": "സഹായിക്കണേ!", "hi": "मदद कीजिए!", "ta": "உதவி!"}),
]
