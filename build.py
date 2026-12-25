"""Builds index.html and p/<slug>.html from the project data below.

Run:  python build.py
"""
import html
import os

from ru import RU

MISSING = []


def R(en):
    """Russian text for an English string (ru.py). Missing ones are collected and fail the build."""
    if en in RU:
        return RU[en]
    MISSING.append(en)
    return en

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://ayfar.dev"
CANON = SITE  # ayfar.dev since 2026-11-06; ayfar.vercel.app redirects here
V = "50"  # cache-busting for images (scripts and fonts carry their own content hash)

# Contact
PHONE = "+994772172358"
PHONE_SHOW = "+994\u00a077\u00a0217\u00a023\u00a058"
WA = "https://wa.me/994772172358"
WA_TEXT = {"az": "Salam Ziya! Sayt sifarişi ilə bağlı yazıram.",
           "en": "Hi Ziya! I am writing about a website.",
           "ru": "Здравствуйте, Зия! Пишу по поводу сайта."}


def wa_order():
    """WhatsApp link with a ready first message in the language of the page being built."""
    from urllib.parse import quote
    return WA + "?text=" + quote(WA_TEXT[LANG], safe="!")
EMAIL = "ziyaazizov9@gmail.com"
SCAN_SITE = "https://saytyoxla.vercel.app"
SCAN_API = SCAN_SITE + "/api/scan"
INSTAGRAM = "https://www.instagram.com/ayfar.web/"
X_URL = "https://x.com/ayfar_web"
FACEBOOK = "https://www.facebook.com/profile.php?id=100081598819007"
YOUTUBE = "https://www.youtube.com/@ayfarweb"  # channel UCIGnzVoj9TA1Ky6qkSWk3yA
GOOGLE_REVIEW = "https://g.page/r/Cfrr1Out_JVWEBM/review"
# Messages from the site form go through Formspree to the e-mail on that Formspree account.
MESSAGE_FORM = "https://formspree.io/f/xbgdeydb"

# Services. price: None shows "price on request"; set e.g. ("150 ₼-dan", "from 150 ₼") to show a number.
SERVICES = [
    dict(icon="⚡", price=None,
         name=("Landing page", "Landing page"),
         desc=("Bir səhifəlik, sürətli sayt: biznesinizi, xidmətlərinizi və əlaqə məlumatlarınızı bir yerdə göstərir.",
               "A fast one-page site that shows your business, services and contacts in one place."),
         feats=(["Mobilə tam uyğun", "WhatsApp və zəng düyməsi", "Google-da görünmək üçün SEO", "Domen və hostinqin qurulması"],
                ["Fully mobile-friendly", "WhatsApp and call buttons", "SEO so Google can find you", "Domain and hosting set up"])),
    dict(icon="🏢", price=None,
         name=("Biznes saytı", "Business website"),
         desc=("Çoxsəhifəli korporativ sayt: xidmətlər, işlərinizdən şəkillər, haqqınızda və əlaqə səhifələri.",
               "A multi-page company site: services, photos of your work, about and contact pages."),
         feats=(["AZ · EN · RU dil dəstəyi", "Real iş şəkilləri, qalereya", "Google Xəritə və əlaqə forması", "Sürət və təhlükəsizlik yoxlaması"],
                ["AZ · EN · RU languages", "Real photos and a gallery", "Google Maps and contact options", "Speed and security check"])),
    dict(icon="🛒", price=None,
         name=("Onlayn mağaza", "Online shop"),
         desc=("Məhsul kataloqu, səbət və sifariş sistemi olan mağaza. Sifarişlər birbaşa WhatsApp-a gəlir.",
               "A shop with a product catalog, cart and ordering. Orders come straight to your WhatsApp."),
         feats=(["Kateqoriyalar və axtarış", "Səbət və sifariş", "WhatsApp ilə sifariş qəbulu", "Məhsulları özünüz yeniləyə bilərsiniz"],
                ["Categories and search", "Cart and checkout", "Orders over WhatsApp", "Update products yourself"])),
]

STEPS = [
    (("Yazırsınız", "You message me"), ("WhatsApp-da biznesinizi və nə istədiyinizi qısaca yazırsınız.", "Tell me on WhatsApp about your business and what you need.")),
    (("Plan və qiymət", "Plan and price"), ("Sizə uyğun həlli, müddəti və qiyməti pulsuz təklif edirəm.", "I send a free proposal with the plan, timeline and price.")),
    (("Dizayn və hazırlanma", "Design and build"), ("Saytı hazırlayıram, siz hər mərhələdə baxıb fikir bildirirsiniz.", "I build the site and you review it at every stage.")),
    (("Canlıya çıxır", "Go live"), ("Domen və hostinqi qururam, sayt Google-da görünməyə başlayır.", "I set up the domain and hosting, and the site goes live on Google.")),
]

# Client reviews: (quote_az, quote_en, name, business). The section stays hidden while this is empty.
# Add only real quotes from real clients.
REVIEWS = [
    ("Ziya MANSIA üçün çox gözəl və sürətli onlayn mağaza hazırladı. Brendimizin ruhunu tam başa düşdü, sifarişlər birbaşa WhatsApp-a gəlir. Hər mərhələdə bizimlə məsləhətləşdi. Tövsiyə edirəm!",
     "Ziya built a beautiful, fast online shop for MANSIA. He fully understood the spirit of our brand, and orders come straight to WhatsApp. He consulted us at every stage. I recommend him!",
     "Kamal", "MANSIA"),  # approved by the client on WhatsApp, 31.10.2026
    ("Onlayn mağazamızı Ziya hazırladı: səbət, sifariş sistemi, üç dil. Sayt sürətli işləyir, telefonda da rahatdır. Sonradan təhlükəsizliyini də yoxlayıb gücləndirdi. Tövsiyə edirəm!",
     "Ziya built our online shop: cart, ordering system, three languages. The site is fast and easy to use on a phone. Later he also audited and hardened its security. I recommend him!",
     "Baxtiyar", "bathshop.az"),  # approved by the client on WhatsApp, 01.11.2026
    ("Nəvəm Ziya sexim üçün çox gözəl sayt hazırladı. Saytda real iş şəkillərimiz, fırladıla bilən 3D detal modeli var, müştərilər birbaşa WhatsApp-dan yazır. Hər şeyi mənimlə məsləhətləşib etdi. Tövsiyə edirəm.",
     "My grandson Ziya built a great website for my workshop. It has real photos of our work and a 3D part model you can rotate, and customers message us directly on WhatsApp. He consulted me on everything. I recommend him.",
     "Telman Əzizov", "Karusel torna emalı sexi"),  # approved by the client, 01.11.2026
]

CATS = {
    "game": ("Oyunlar", "Games"),
    "research": ("Tədqiqat", "Research"),
    "service": ("Xidmət və alətlər", "Services &amp; tools"),
    "web": ("Biznes saytları", "Business websites"),
}

P = [
    dict(
        slug="metro-tycoon", cat="game", status="on", c1="#ff4fd8", c2="#ffc94d",
        name=("Metro Tycoon", "Metro Tycoon"),
        url="https://siloveu.itch.io/metro-tycoon", show="siloveu.itch.io/metro-tycoon",
        tag=("Oyun · Brauzerdə", "Game · In the browser"),
        go=("İndi oyna", "Play now"), media=("scene", "metro"),
        metric=("₼ 2 mlrd", "manata qədər pul yığa bilərsən, sonra deponu 8 milyarda qaldırırsan.",
                "You can stack up to 2 billion manat, then upgrade your vault to 8 billion."),
        summary=("Bakı metrosunda qatar sürmə və biznes qurma oyunu: metronu qur, qatarı sür, milyonçu ol. İçərişəhərdən Həzi Aslanova qədər stansiya aç, coin yığ, maneələri keç, gizli kodları tap.",
                 "A train-driving tycoon game on the Baku metro: build the metro, drive the train, become a millionaire. Open stations from İçərişəhər to Həzi Aslanov, collect coins, beat obstacles and find hidden codes."),
        body=(["Metro Tycoon Bakı metrosunda keçən qatar sürmə və biznes qurma oyunudur. Qatarı İçərişəhərdən Həzi Aslanova qədər sürürsən. Yol boyu yeni stansiyalar açırsan: qatar orada dayanır, sərnişin götürür və sənə bonus verir.",
               "Yol boyu düzülmüş coinləri toplayıb pul qazanırsan. Qazancla vaqon, bilet, avtopilot, qatar və yol dizaynları, sürücün üçün paltar və kostyumlar alırsan, xarakterini dəyişirsən (Kamran, Leyla və başqaları).",
               "Oyunda iki valyuta var: manat və dollar (2 ₼ = 1 $). Əvvəlcə 2 milyard manat və 1 milyard dollara qədər yığa bilərsən, sonra deponu artırıb limiti 8 milyarda qaldırırsan."],
              ["Metro Tycoon is a train-driving and tycoon game set on the Baku metro. You drive from İçərişəhər all the way to Həzi Aslanov, opening new stations where the train stops, picks up passengers and pays you a bonus.",
               "Collect the coins lined up along the track and spend your earnings on wagons, tickets, autopilot, train and track designs, and outfits for your driver, or switch characters (Kamran, Leyla and more).",
               "There are two currencies, manat and dollars (2 ₼ = 1 $). At first you can hold up to 2 billion manat and 1 billion dollars, then upgrade your vault to raise the limit to 8 billion."]),
        bullets=(["<b>Maneələr:</b> yanğını şlanqla söndür, daş divarı silahla və ya Boşluq düyməsi ilə qır, elektrik telini ekrana toxunub kəs, qırıq relsi təmir et.",
                  "<b>Buz:</b> 28 May-dan sonra yol buz bağlayır, qatar sabit sürətlə sürüşür. Təkər yüksəlişi buzdan keçmə müddətini 8 saniyədən 3-ə endirir.",
                  "<b>Sirlər:</b> stansiyalarda tapmaca kimi gizlədilmiş kodlar gizli \"İnterfeys 2\"-ni açır. 100 milyon manatı almaza çevirsən, sirli \"Sevgi xətti\" açılır.",
                  "<b>Onlayn:</b> 2 oyunçu yarışı, hesab sistemi (istənilən cihazdan giriş), hədiyyə kodları, gündəlik bonus.",
                  "<b>Ədalətli oyun:</b> autoclicker aşkarlanır, söyüş işlədən hesab bloklanır.",
                  "<b>İdarəetmə:</b> telefonda ekrana basıb saxla, kompüterdə W / S və ya ↑ / ↓. Dillər: Azərbaycan, ingilis, rus."],
                 ["<b>Obstacles:</b> put out fires with a hose, smash stone walls with a gun or the Space key, cut live wires by tapping, repair broken rails.",
                  "<b>Ice:</b> after 28 May the track ices over and the train slides at a fixed speed. A wheel upgrade cuts the ice crossing from 8 seconds to 3.",
                  "<b>Secrets:</b> codes hidden as puzzles at stations unlock a secret \"Interface 2\". Turn 100 million manat into a diamond to open the mysterious \"Love Line\".",
                  "<b>Online:</b> 2-player races, accounts you can use on any device, gift codes and a daily bonus.",
                  "<b>Fair play:</b> auto-clickers are detected and accounts that swear get blocked.",
                  "<b>Controls:</b> press and hold the screen on a phone, or W / S or ↑ / ↓ on a computer. Languages: Azerbaijani, English, Russian."]),
        chips=["HTML5", "Canvas", "AZ · EN · RU", "itch.io"],
        github=None, note=None,
    ),
    dict(
        slug="provguard", cat="research", status="on", c1="#34f5b0", c2="#5b8cff",
        name=("ProvGuard", "ProvGuard"),
        url="https://provguard.vercel.app", show="provguard.vercel.app",
        tag=("Tədqiqat · Alət", "Research · Tool"), go=("Sayta keç", "Open site"), media=("reel", 4),
        metric=("33%→0%", "Canlı Qwen3 8B agentində hücum uğuru ProvGuard ilə belə düşdü. AgentDojo bank hücumlarının 144/144-ü dayandırıldı.",
                "Attack success on a live Qwen3 8B agent with ProvGuard. All 144 of 144 AgentDojo banking attacks were stopped."),
        summary=("AI agentlərini prompt injection hücumlarından qoruyan açıq mənbəli Python kitabxanası. Mətnin zərərli olub-olmadığını təxmin etmir, hər həssas arqumentin hansı mənbədən gəldiyini yoxlayır.",
                 "An open-source Python library that protects AI agents from prompt injection. It doesn't guess whether text is malicious; it checks which source supplied each sensitive argument."),
        body=(["AI agentləri yad adamların yazdığı e-poçtları, veb səhifələri və sənədləri oxuyur, sonra pul köçürmə, məktub göndərmə kimi real əməliyyatlar edir. Hücumçu mətnin içinə gizli əmr yazıb agenti idarə edə bilər.",
               "ProvGuard bu problemi fərqli yolla həll edir. Agentin gördüyü hər mətni etiketləyir (etibarlı və ya etibarsız), alət çağırılmazdan əvvəl isə hər arqumentin (alıcı, IBAN, məbləğ) haradan gəldiyini yoxlayır. Yalnız e-poçtda görünən IBAN, e-poçtun necə yazılmasından asılı olmayaraq, pul köçürə bilməz.",
               "Saytda brauzerdə işləyən playground var: agenti \"hijack\" edib ProvGuard-ın necə qərar verdiyini canlı görmək olar. Nəticələr AgentDojo (ETH Zürich) benchmark-ında ölçülüb."],
              ["AI agents read e-mails, web pages and documents written by strangers, then take real actions like sending money or e-mail. An attacker can hide an instruction in that text and steer the agent.",
               "ProvGuard takes a different approach. It labels everything the agent sees as trusted or untrusted, and before a tool runs it checks where each argument (recipient, IBAN, amount) came from. An IBAN that only appears in an e-mail cannot move money, however the e-mail is worded.",
               "The site has an in-browser playground where you can hijack an agent and watch ProvGuard decide. Results are measured on the AgentDojo benchmark from ETH Zürich."]),
        bullets=(["<b>AgentDojo, modelsiz:</b> bank 144/144 (100%), Slack 97/105 (92%), workspace 200/240 (83%), travel 79/120 (66%).",
                  "<b>Canlı agent:</b> Qwen3 8B-də hücum uğuru 16/48-dən 0/48-ə düşdü, faydalılıq ölçülə biləcək qədər azalmadı.",
                  "<b>Açıq məhdudiyyətlər:</b> nəyi tuta bilmədiyi README-də açıq yazılıb."],
                 ["<b>AgentDojo, model-free:</b> banking 144/144 (100%), Slack 97/105 (92%), workspace 200/240 (83%), travel 79/120 (66%).",
                  "<b>Live agent:</b> on Qwen3 8B, attack success fell from 16/48 to 0/48 with no measurable utility drop.",
                  "<b>Honest limits:</b> what it can't catch is written up front in the README."]),
        chips=["Python", "LLM agents", "AgentDojo", "Ollama"],
        github="https://github.com/ziko-asm/provguard", note=None,
    ),
    dict(
        slug="prompt-injection-detector", cat="research", status="on", c1="#5b8cff", c2="#34f5b0",
        name=("Prompt Injection Detector Benchmark", "Prompt Injection Detector Benchmark"),
        url="https://prompt-injection-detector-snowy.vercel.app/", show="prompt-injection-detector-snowy.vercel.app",
        tag=("Tədqiqat · Benchmark", "Research · Benchmark"), go=("Sayta keç", "Open site"), media=("reel", 3),
        metric=("0.97→0.54", "Transformerin F1-i öz datasetində 0.97-dir, başqa datasetdə 0.54-ə düşür.",
                "Transformer F1 on its own dataset vs. on the other one."),
        summary=("Prompt injection detektorlarının həqiqətən nə qədər etibarlı olduğunu ölçən tədqiqat. Beş növ detektor iki açıq datasetdə öyrədilib, sonra hər biri o biri datasetdə də yoxlanılıb.",
                 "A study of how reliable prompt injection detectors really are. Five kinds of detector were trained on two public datasets and tested on each other's data."),
        body=(["Bir çox şirkət AI chatbotunu qorumaq üçün \"zərərli mətni tanıyan\" detektorlardan istifadə edir. Bu tədqiqat həmin detektorların data dəyişəndə nə qədər etibarlı qaldığını yoxlayır.",
               "Beş növ detektor sınanıb: açar söz qaydası, TF-IDF + logistik reqressiya, fine-tune olunmuş çoxdilli DistilBERT transformer, kaskad sistem və lokal Llama 3.2 3B və Llama 3.1 8B modelləri (LLM hakim). Öyrədilən detektorlar iki açıq datasetdən (deepset və jackhhao) birində öyrədilib, o birində test olunub; Llama modelləri isə heç öyrədilmədən sınanıb.",
               "Nəticə: eyni datasetdə 0.96–0.98 F1 göstərən detektor digər datasetdə ya hücumların çoxunu buraxır, ya da zərərsiz mətnlərin 97%-nə qədərini bloklayır. Sayt bütün nəticələri interaktiv qrafiklər, sürət-dəqiqlik müqayisəsi və tam cədvəllə göstərir."],
              ["Many companies protect their AI chatbots with detectors that try to recognise malicious text. This study checks how reliable those detectors stay when the data changes.",
               "Five kinds of detector were tested: a keyword rule, TF-IDF + logistic regression, a fine-tuned multilingual DistilBERT transformer, a cascade, and local Llama 3.2 3B and Llama 3.1 8B models as LLM judges. The trained detectors learned on one of two public datasets (deepset and jackhhao) and were tested on the other; the Llama models were used with no training.",
               "The result: a detector that scores 0.96–0.98 F1 on its own dataset either misses most attacks on the other one or blocks up to 97% of harmless text. The site shows every result with interactive charts, a speed-vs-accuracy plot and the full table."]),
        bullets=(["<b>İki datasetdə birgə öyrətmək</b> boşluğun çoxunu bağlayır.",
                  "<b>Llama 3.1 8B</b> heç öyrədilmədən jackhhao-da 0.947 F1 alır, amma transformerdən 2100 dəfə yavaşdır.",
                  "<b>Kaskad</b> özündən əmin, amma səhv olan modeli xilas edə bilmir."],
                 ["<b>Training on both datasets</b> closes most of the gap.",
                  "<b>Llama 3.1 8B</b> reaches 0.947 F1 on jackhhao with no training, but is 2,100× slower than the transformer.",
                  "<b>A cascade</b> cannot rescue a model that is confidently wrong."]),
        chips=["PyTorch", "DistilBERT", "scikit-learn", "Llama 3"],
        github="https://github.com/ziko-asm/prompt-injection-detector", note=None,
    ),
    dict(
        slug="graphguard-iot", cat="research", status="on", c1="#34f5b0", c2="#ff7a45",
        name=("GraphGuard IoT", "GraphGuard IoT"),
        url="https://graphguard-iot.vercel.app/", show="graphguard-iot.vercel.app",
        tag=("Tədqiqat · IoT", "Research · IoT"), go=("Sayta keç", "Open site"), media=("reel", 3),
        metric=("0.70→0.01", "Botlar koordinasiyalı hərəkət edəndə GCN-in F1-i belə düşür.",
                "GCN F1 when the bots coordinate."),
        summary=("IoT şəbəkəsində ələ keçirilmiş cihazları (botnet) tapan qraf neyron şəbəkələrinin hücuma davamlılığını ölçən interaktiv benchmark.",
                 "An interactive benchmark of how well graph neural networks that find compromised IoT devices (botnets) hold up under attack."),
        body=(["Ağıllı evlərdə, zavodlarda minlərlə IoT cihazı bir-biri ilə danışır. Onlardan biri ələ keçiriləndə onu tapmaq üçün qraf neyron şəbəkələrindən (GNN) istifadə olunur. Bu layihə həmin detektorların hücum altında nə qədər davam gətirdiyini ölçür.",
               "GCN, GAT və GraphSAGE modelləri 1500 cihazlı IoT şəbəkəsində öyrədilib. Sonra iki yolla hücuma məruz qalıblar: şəbəkə əlaqələrini dəyişməklə (gradient və DICE hücumları) və botların öz trafikini dəyişməklə (PGD). DropEdge, kosinus budama və adversarial təlim müdafiələri müqayisə olunur.",
               "Sayt interaktivdir: hücum gücünü sürüşdürüb hər modelin necə çökdüyünü izləmək olar. 5 seed, hər rəqəm bir əmrlə təkrarlanır."],
              ["Thousands of IoT devices talk to each other in smart homes and factories. When one is compromised, graph neural networks (GNNs) are used to find it. This project measures how well those detectors hold up under attack.",
               "GCN, GAT and GraphSAGE were trained on a 1,500-device IoT network, then attacked in two ways: by rewiring links (gradient and DICE attacks) and by bots shifting their own traffic (PGD). DropEdge, cosine pruning and adversarial training are compared as defences.",
               "The site is interactive: drag the attack budget and watch each model degrade. 5 seeds, every number reproducible with one command."]),
        bullets=(["<b>Yalnız GraphSAGE</b> qrafdan real fayda görür (F1 0.81, AUC 0.97).",
                  "<b>Struktur hücumları</b> 3–8 F1 bal azaldır.",
                  "<b>Heç bir müdafiə pulsuz deyil</b> və heç biri koordinasiyalı yayınmanı tam həll etmir."],
                 ["<b>Only GraphSAGE</b> gets real value from the graph (F1 0.81, AUC 0.97).",
                  "<b>Structural attacks</b> cost 3–8 F1 points.",
                  "<b>No defence is free</b>, and none fixes coordinated evasion."]),
        chips=["PyTorch Geometric", "GNN", "FastAPI", "GNNExplainer"],
        github="https://github.com/ziko-asm/gnn-nids-robustt", note=None,
    ),
    dict(
        slug="ai-nids-lab", cat="research", status="on", c1="#ff7a45", c2="#34f5b0",
        name=("AI-NIDS Robustness Lab", "AI-NIDS Robustness Lab"),
        url="https://ai-nids-adversarial-benchmark-publi.vercel.app", show="ai-nids-adversarial-benchmark-publi.vercel.app",
        tag=("Tədqiqat · Şəbəkə", "Research · Network"), go=("Sayta keç", "Open site"), media=("scene", "nids"),
        metric=("3.7×", "UNSW-NB15-də hücumlar normal trafikə 3.7 dəfə yaxındır, ona görə detektorlar orada çökür.",
                "UNSW-NB15 attacks sit 3.7× closer to benign traffic, so detectors break there."),
        summary=("Şəbəkə hücumlarını aşkarlayan neyron şəbəkələrinin, hücumçu trafikini bir az dəyişəndə nə qədər asan aldandığını ölçən tədqiqat, interaktiv dashboard ilə.",
                 "A study of how easily neural network intrusion detectors are fooled when an attacker slightly reshapes their own traffic, with an interactive dashboard."),
        body=(["Neyron şəbəkə şəbəkə hücumlarını 99.9% dəqiqliklə tanıya bilər. Bəs hücumçu öz trafikini bir az dəyişsə, nə olur? Bu tədqiqat məhz bunu ölçür.",
               "MLP və 1D-CNN modelləri iki datasetdə öyrədilib: köhnə KDD Cup 1999 və daha müasir UNSW-NB15. Sonra FGSM və PGD hücumları ilə iki təhlükə modeli altında yoxlanılıb. Adversarial təlim müdafiə kimi sınanıb, hücumların gradient boosted ağaclara keçib-keçmədiyi ölçülüb, qərarlar Integrated Gradients ilə izah olunub.",
               "Əsas nəticə: KDD-də davamlı görünən detektorlar UNSW-NB15-də çökür, standart müdafiə isə orada iflasa uğrayır."],
              ["A neural network can detect network intrusions with 99.9% accuracy. But what happens when the attacker slightly reshapes their own traffic? That is what this study measures.",
               "MLP and 1D-CNN models were trained on two datasets, the old KDD Cup 1999 and the newer UNSW-NB15, then attacked with FGSM and PGD under two threat models. Adversarial training is tested as a defence, transfer to gradient-boosted trees is measured, and decisions are explained with Integrated Gradients.",
               "The headline: detectors that look robust on KDD break on UNSW-NB15, and the standard defence collapses there."]),
        bullets=(["<b>Standart adversarial təlim</b> UNSW-NB15-də CNN-in təmiz aşkarlama dərəcəsini 0.025-ə endirir.",
                  "<b>Qarışıq təlim</b> çöküşün qarşısını alır, amma davamlılığı şişirdilmiş görünür.",
                  "<b>Ağaclar</b> transfer hücumlarına qarşı daha yaxşı dayanır."],
                 ["<b>Standard adversarial training</b> drops the CNN's clean detection rate to 0.025 on UNSW-NB15.",
                  "<b>Mixed training</b> avoids the collapse, but its robustness is overstated.",
                  "<b>Trees</b> hold up better against transferred attacks."]),
        chips=["PyTorch", "1D-CNN", "PGD / FGSM", "Streamlit"],
        github="https://github.com/ziko-asm/ai-nids-adversarial-benchmark", note=None,
    ),
    dict(
        slug="agent-audit", cat="service", status="on", c1="#5b8cff", c2="#ff4fd8",
        name=("Agent Audit", "Agent Audit"),
        url="https://agent-audit-ten.vercel.app/", show="agent-audit-ten.vercel.app",
        tag=("Xidmət", "Service"), go=("Sayta keç", "Open site"), media=("reel", 3),
        metric=("$0", "mini-skan həmişə pulsuzdur. Tam audit $400–800, aylıq monitorinq $150–300.",
                "the mini-scan is always free. Full audit $400–800, monthly monitoring $150–300."),
        summary=("Şirkətlərin AI chatbot və agentləri üçün təhlükəsizlik auditi xidməti: hücumları sınayır, sübutlar və konkret düzəlişlərlə hesabat verir.",
                 "A security audit service for companies' AI chatbots and agents: it runs real attacks and delivers a report with evidence and concrete fixes."),
        body=(["Əksər şirkətlər AI chatbotunu prompt injection-a qarşı heç yoxlamadan istifadəyə verir. Chatbot e-poçt, sənəd və ya veb səhifə oxuyub alətlərdən istifadə edirsə, ona yazan hər kəs onu idarə etməyə cəhd edə bilər.",
               "Agent Audit sistemi prompt injection, jailbreak, məlumat sızması, alət sui-istifadəsi və sistem promptunun oğurlanması hücumlarına qarşı test edir. Hər cavab hücumun işlədiyinə dair sübut üçün qiymətləndirilir. Sonda icmal, ciddilik cədvəli, sübutlar və düzəlişlərlə PDF hesabat verilir.",
               "Test yalnız sistem sahibinin yazılı icazəsi ilə aparılır."],
              ["Most teams ship an AI chatbot without ever testing it against prompt injection. If the assistant reads e-mails, documents or web pages and can call tools, anyone who writes to it can try to steer it.",
               "Agent Audit tests the system for prompt injection, jailbreaks, data exfiltration, tool misuse and system-prompt leakage. Each response is scored for evidence that an attack worked, and the result is a PDF report with an executive summary, a severity table, evidence and fixes.",
               "Testing only starts once the system owner has given written permission."]),
        bullets=(["<b>Pulsuz mini-skan:</b> 10–15 hücum yoxlaması, 1 səhifəlik xülasə.",
                  "<b>Tam audit ($400–800):</b> bütün hücum kitabxanası, çoxaddımlı ssenarilər, PDF hesabat, 30 dəqiqəlik zəng.",
                  "<b>Aylıq monitorinq ($150–300):</b> model və ya prompt dəyişəndə geriləmələri tutur."],
                 ["<b>Free mini-scan:</b> 10–15 attack probes and a one-page summary.",
                  "<b>Full audit ($400–800):</b> the full attack library, multi-turn scenarios, a PDF report and a 30-minute call.",
                  "<b>Monthly monitoring ($150–300):</b> catches regressions when prompts or models change."]),
        chips=["LLM security", "Red teaming", "PDF report"],
        github=None, note=None,
    ),
    dict(
        slug="saytyoxla", cat="service", status="on", c1="#34f5b0", c2="#5b8cff",
        name=("SaytYoxla", "SaytYoxla"),
        url="https://saytyoxla.vercel.app", show="saytyoxla.vercel.app",
        tag=("Pulsuz alət", "Free tool"), go=("Sayta keç", "Open site"), media=("scene", "yox"),
        metric=("30 san", "ərzində saytın təhlükəsizliyi, sürəti, mobil uyğunluğu və Google görünüşü yoxlanır.",
                "to check a site's security, speed, mobile readiness and Google visibility."),
        summary=("Azərbaycandakı kiçik bizneslər üçün pulsuz sayt yoxlama aləti. Nəticəni Azərbaycan, ingilis və ya rus dilində sadə sözlərlə izah edir, 0–100 bal və A–F qiymət verir.",
                 "A free website check for small businesses in Azerbaijan. It explains the result in plain Azerbaijani, English or Russian with a 0–100 score and an A–F grade."),
        body=(["Kiçik biznes sahibləri çox vaxt saytlarının təhlükəsiz olub-olmadığını, Google-da necə göründüyünü bilmir. SaytYoxla bunu 30 saniyədə, texniki biliyə ehtiyac olmadan göstərir.",
               "Saytın ünvanını yazırsınız: alət səhifəni bir dəfə yükləyir, TLS sertifikatına və iki açıq DNS qeydinə (SPF, DMARC) baxır. Hər tapıntı üçün status, sadə izah və düzəliş yolu verilir. Hesabatı PDF kimi çap etmək və WhatsApp ilə əlaqə saxlamaq olar.",
               "Alət yalnız adi ziyarətçinin brauzerinin gördüyünə baxır: gizli yolları yoxlamır, saytı sındırmağa cəhd etmir."],
              ["Small business owners often don't know whether their site is secure or how it looks to Google. SaytYoxla shows them in 30 seconds, with no technical knowledge needed.",
               "Enter an address: the tool loads the page once and checks the TLS certificate and two public DNS records (SPF, DMARC). Every finding comes with a status, a plain explanation and a fix. The report can be printed as a PDF, and there is a WhatsApp contact button.",
               "It only looks at what any visitor's browser sees: it never probes hidden paths or tries to break in."]),
        bullets=(["<b>Təhlükəsizlik:</b> HTTPS, sertifikat müddəti, HSTS, CSP, clickjacking qoruması, versiya sızması.",
                  "<b>E-poçt:</b> SPF və DMARC qeydləri.",
                  "<b>Sürət, mobil və Google:</b> cavab müddəti, HTML ölçüsü, viewport, başlıq, təsvir."],
                 ["<b>Security:</b> HTTPS, certificate expiry, HSTS, CSP, clickjacking protection, version disclosure.",
                  "<b>E-mail:</b> SPF and DMARC records.",
                  "<b>Speed, mobile &amp; Google:</b> response time, HTML size, viewport, title, description."]),
        chips=["Python", "FastAPI", "React", "TypeScript"],
        github="https://github.com/ziko-asm/saytyoxla",
        note=None,
    ),
    dict(
        slug="pharmaris", cat="web", status="on", c1="#2dd4bf", c2="#5b8cff",
        name=("PHARMARIS", "PHARMARIS"),
        url="https://pharmaris-v2.vercel.app/", show="pharmaris-v2.vercel.app",
        tag=("Biznes saytı · 3D", "Business site · 3D"), go=("Sayta keç", "Open site"), media=("reel", 4),
        metric=("3D", "canlı 3D: minlərlə hissəcikdən ibarət kapsul səhifəni sürüşdürdükcə yeni formalara düşür.",
                "live 3D: a capsule made of thousands of particles takes new shapes as you scroll."),
        summary=("Özbəkistanın əczaçılıq şirkəti PHARMARIS üçün hazırladığım 10 səhifəlik sayt: scroll etdikcə dəyişən 3D kapsul, dərman kataloqu və üç dil.",
                 "A 10-page website I built for PHARMARIS, a pharmaceutical company in Uzbekistan: a 3D capsule that changes as you scroll, a medicine catalogue and three languages."),
        body=(["PHARMARIS Özbəkistanda fəaliyyət göstərən əczaçılıq şirkətidir: 4 ölkədən 5 istehsalçının dərman və qida əlavələrini bazara çıxarır.",
               "Ana səhifənin mərkəzində minlərlə hissəcikdən yığılmış 3D kapsul durur. Səhifəni sürüşdürdükcə hissəciklər dağılıb yeni formalara yığılır və şirkətin hekayəsini danışır.",
               "Kataloqda 12 məhsul 4 sahə üzrə bölünüb. Hər məhsulun öz səhifəsi və yüklənə bilən təlimatı var. Həkimlər, tərəfdaşlar, xəbərlər və vakansiyalar üçün ayrıca səhifələr hazırlanıb."],
              ["PHARMARIS is a pharmaceutical company in Uzbekistan that brings medicines and supplements from 5 manufacturers in 4 countries to the market.",
               "The centrepiece of the home page is a 3D capsule made of thousands of particles. As you scroll, they scatter and gather into new shapes that tell the company's story.",
               "The catalogue sorts 12 products into 4 areas. Each product has its own page and a leaflet to download. There are separate pages for doctors, partners, news and careers."]),
        bullets=(["<b>3D səhnə:</b> brauzerdə real vaxtda çəkilir, video deyil.",
               "<b>Kataloq:</b> 12 məhsul, 4 sahə, hər biri üçün PDF təlimat.",
               "<b>Dillər:</b> özbək, rus, ingilis."],
                 ["<b>3D scene:</b> drawn in real time in the browser, not a video.",
               "<b>Catalogue:</b> 12 products in 4 areas, each with a PDF leaflet.",
               "<b>Languages:</b> Uzbek, Russian, English."]),
        chips=["Three.js", "WebGL", "UZ · RU · EN", "Vercel"],
        github=None, note=None,
    ),
    dict(
        slug="bathshop", cat="web", status="on", c1="#ffc94d", c2="#5b8cff",
        name=("bathshop.az", "bathshop.az"),
        url="https://bathshop-az-selling-site.vercel.app/", show="bathshop-az-selling-site.vercel.app",
        tag=("Onlayn mağaza", "Online shop"), go=("Sayta keç", "Open site"), media=("reel", 3),
        metric=("3 dil", "Azərbaycan, ingilis və rus dillərində işləyir.", "Works in Azerbaijani, English and Russian."),
        summary=("Bakıda hamam və isitmə avadanlıqları satan onlayn mağaza: su qızdırıcıları, qaz kombiləri, su nasosları. Səbət və sifariş sistemi ilə.",
                 "An online store for bathroom and heating equipment in Baku: water heaters, gas boilers and water pumps, with a cart and ordering."),
        body=(["bathshop.az Bakıda hamam və isitmə avadanlıqları satan onlayn mağazadır. Məhsullar kateqoriyalara bölünüb: su qızdırıcıları, qaz kombiləri və su nasosları.",
               "Müştəri məhsulları filtrləyir, ətraflı məlumata baxır, səbətə atır və sifarişi təsdiq edir. Sifarişlər ayrıca backend xidmətində işlənir. Saytda WhatsApp düyməsi, Bakı daxili sürətli çatdırılma və rəsmi zəmanət haqqında məlumat var."],
              ["bathshop.az is an online store for bathroom and heating equipment in Baku. Products are sorted into categories: water heaters, gas boilers and water pumps.",
               "Customers filter products, view details, add them to a cart and confirm an order, which is handled by a separate backend service. The site has a WhatsApp button and information on fast delivery within Baku and official warranty."]),
        bullets=(["<b>Kataloq:</b> kateqoriya filtrləri, qiymətlər, məhsul səhifələri.",
                  "<b>Səbət və sifariş:</b> səbətə at, sifarişi təsdiq et.",
                  "<b>Dillər:</b> Azərbaycan, ingilis, rus."],
                 ["<b>Catalogue:</b> category filters, prices, product pages.",
                  "<b>Cart &amp; checkout:</b> add to cart and confirm the order.",
                  "<b>Languages:</b> Azerbaijani, English, Russian."]),
        chips=["JavaScript", "Backend API", "AZ · EN · RU", "Vercel"],
        github=None, note=None,
    ),
    dict(
        slug="mexaniki-emal", cat="web", status="on", c1="#ffc94d", c2="#ff7a45",
        name=("Karusel torna emalı", "Vertical lathe machining"),
        url="https://mexaniki-emal.vercel.app/", show="mexaniki-emal.vercel.app",
        tag=("Biznes saytı", "Business site"), go=("Sayta keç", "Open site"), media=("reel", 3),
        metric=("Ø1750", "mm-ə qədər detallar. Adi tornada bu ölçü təxminən Ø400 mm olur.",
                "mm maximum part diameter, vs. about Ø400 mm on a standard lathe."),
        summary=("Mühəndis Telman Əzizovun Bakıdakı karusel torna emalı sexi üçün sayt: sürüşdürdükcə 3D dönən iş şəkilləri qalereyası və birbaşa WhatsApp sifarişi.",
                 "A website for engineer Telman Azizov's vertical lathe workshop in Baku, with a 3D gallery of real workshop photos that moves as you scroll and direct WhatsApp ordering."),
        body=(["Bu sayt mühəndis Telman Əzizovun Bakıdakı karusel torna emalı sexi üçün hazırlanıb. Sex diametri 1750 mm-ə qədər olan iri sənaye detallarını emal edir: flanslar, halqalar, reduktor və nasos gövdələri, barabanlar, çarx gövdələri, plitələr və çertyoj üzrə işlər.",
               "Dizayn tünd fonda, narıncı vurğularla, iri və aydın başlıqlarla qurulub. Səhifəni sürüşdürdükcə real istehsalat şəkilləri bir sətirdə keçir və 3D dönür. Saytda sifariş qaydası, tez-tez verilən suallar, ünvan, birbaşa zəng və WhatsApp düymələri var. Google axtarışı üçün optimallaşdırılıb."],
              ["This site was built for engineer Telman Azizov's vertical lathe (carousel) workshop in Baku. The workshop machines large industrial parts up to 1,750 mm in diameter: flanges, rings, gearbox and pump housings, drums, wheel bodies, plates and parts made from drawings.",
               "The design is dark with orange accents and large, clear headings. As you scroll, real workshop photos slide sideways and turn in 3D. There is a guide to ordering, answers to common questions, the address, and buttons to call or message on WhatsApp. It is optimised for Google search."]),
        bullets=(["<b>3D qalereya:</b> səhifəni sürüşdürdükcə iş şəkilləri bir sətirdə keçir və dönür.",
                  "<b>Görülən işlər:</b> 9 real istehsalat şəkli, böyüdülə bilən.",
                  "<b>Dillər:</b> Azərbaycan, rus, ingilis."],
                 ["<b>3D gallery:</b> as you scroll, the workshop photos move along one row and turn.",
                  "<b>Past work:</b> 9 real workshop photos you can zoom.",
                  "<b>Languages:</b> Azerbaijani, Russian, English."]),
        chips=["3D qalereya", "SEO", "WhatsApp", "AZ · RU · EN"],
        github=None, note=None,
    ),
    dict(
        slug="mansia", cat="web", status="on", c1="#c084fc", c2="#ffc94d",
        name=("MANSIA", "MANSIA"),
        url="https://mansia.az/", show="mansia.az",
        tag=("Onlayn mağaza · Brend", "Online shop · Brand"), go=("Sayta keç", "Open site"), media=("reel", 4),
        metric=("11 növ", "təbii sabun, hər biri 95 qram, 5 kateqoriyada: üz, bədən, saç, xanımlar, xüsusi qulluq.",
                "of natural soap, 95 g each, in 5 categories: face, body, hair, women and special care."),
        summary=("Zəfərandan ilhamlanan təbii, əl işi sabun brendi MANSIA üçün onlayn mağaza: kolleksiya, hədiyyə qutuları, brendin hekayəsi və WhatsApp ilə sifariş.",
                 "An online shop for MANSIA, a brand of natural handmade soaps inspired by saffron: the collection, gift boxes, the brand story and ordering through WhatsApp."),
        body=(["MANSIA zəfərandan ilhamlanan təbii, əl işi sabunlar istehsal edən brenddir: zəfəran, yağlı zəfəran, sidr, düyü, çobanyastığı, qızılgül, dəfnə, rozmarin, kükürd və başqaları. Bu sayt brendin onlayn mağazası və vizit kartıdır.",
               "Müştəri kolleksiyaya baxır, sabunu kateqoriyaya görə süzür, karta toxunanda ətraflı məlumat, şəkillər və istifadə qaydası açılır. Səbət seçimləri və cəmi məbləği göstərir, bir düymə ilə sifariş hazır mesaj kimi WhatsApp-a göndərilir. Ödəniş sifariş təsdiqləndikdən sonra kartla edilir.",
               "Saytda hədiyyə qutuları, brendin 2022-ci ildə zəfəran soğanaqları ilə başlayan hekayəsi, \"Necə sifariş edim?\" bələdçisi və müştəri rəyləri bölməsi də var. Dizayn brendin bənövşəyi və qızılı rənglərində, zərif serif şriftlərlə hazırlanıb."],
              ["MANSIA is a brand of natural handmade soaps inspired by saffron: saffron, saffron oil, cedar, rice, chamomile, rose, bay leaf, rosemary, sulphur and more. This site is the brand's online shop and calling card.",
               "Customers browse the collection, filter soaps by category, and tap a card to open details, photos and how to use it. The cart shows the selection and total, and one button sends the order to WhatsApp as a ready-made message. Payment is by card once the order is confirmed.",
               "The site also has gift boxes, the brand story that began with saffron bulbs in 2022, a \"How do I order?\" guide and a reviews section. The design uses the brand's purple and gold with elegant serif type."]),
        bullets=(["<b>Kolleksiya:</b> 11 növ sabun, kateqoriya filtrləri, hər sabun üçün ətraflı pəncərə.",
                  "<b>Sifariş:</b> səbət, cəmi məbləğ, bir düymə ilə WhatsApp sifarişi, kartla ödəniş.",
                  "<b>Hədiyyəlik:</b> 6 sabunluq kraft hədiyyə qutusu və fotoqalereya.",
                  "<b>Brend hekayəsi:</b> zəfəran tarlasından sabuna qədər yol, zaman xətti ilə."],
                 ["<b>Collection:</b> 11 kinds of soap, category filters and a detail window for each.",
                  "<b>Ordering:</b> cart, running total, one-tap WhatsApp order, card payment.",
                  "<b>Gifts:</b> a 6-soap kraft gift box and a photo gallery.",
                  "<b>Brand story:</b> from the saffron field to the soap, told as a timeline."]),
        chips=["HTML · CSS · JS", "WhatsApp sifariş", "Mobil uyğun", ".az domen"],
        github=None, note=None,
    ),
    dict(
        slug="inci-jewellery", cat="web", status="on", c1="#f0c75e", c2="#ff9d6c",
        name=("İnci Jewellery", "İnci Jewellery"),
        url="https://inci-jewellery.vercel.app/", show="inci-jewellery.vercel.app",
        tag=("Vitrin saytı · Zərgərlik", "Showcase · Jewellery"), go=("Sayta keç", "Open site"), media=("reel", 3),
        metric=("1 klik", "ilə müştəri seçdiyi məhsulu WhatsApp-da soruşur, mesaj hazır yazılır.",
                "is all it takes to ask about a piece on WhatsApp: the message is already written."),
        summary=("Qızıl zinət əşyaları mağazası üçün zərif vitrin saytı: hər məhsulun şəkli, çəkisi, əyarı və WhatsApp düyməsi. Məhsulları mağaza özü əlavə edir.",
                 "An elegant showcase site for a gold jewellery shop: every piece has its photo, weight, carat and a WhatsApp button. The shop adds products itself."),
        body=(["İnci Jewellery qızıl zinət əşyaları mağazasıdır. Sayt telefon üçün düşünülüb: tünd fon, qızılı çərçivələr və iri şəkillər diqqəti yalnız məhsula yönəldir.",
               "Hər məhsulun altında çəkisi, əyarı, istehsal ölkəsi və varsa qiyməti yazılır. \"Bu məhsulu soruş\" düyməsi məhsulun adı yazılmış hazır mesajla WhatsApp-ı açır.",
               "Mağazanın öz admin paneli var: telefondan şəkil və ya video seçib məhsul əlavə etmək, qiyməti dəyişmək və silmək olur. Bunun üçün proqramçıya ehtiyac yoxdur."],
              ["İnci Jewellery is a gold jewellery shop. The site is designed for phones: a dark background, golden frames and large photos keep all attention on the pieces.",
               "Under each piece are its weight, carat, country of origin and, where given, the price. The \"Ask about this item\" button opens WhatsApp with a message that already names the piece.",
               "The shop has its own admin panel: pick a photo or video on the phone, add a product, change its price or remove it. No developer is needed."]),
        bullets=(["<b>Admin panel:</b> məhsul, şəkil, video və qiymət telefondan idarə olunur.",
               "<b>WhatsApp sifarişi:</b> hər məhsul üçün hazır mesaj.",
               "<b>Dizayn:</b> tünd fon, qızılı detallar, iri şəkillər."],
                 ["<b>Admin panel:</b> products, photos, videos and prices are managed from a phone.",
               "<b>WhatsApp ordering:</b> a ready-made message for every piece.",
               "<b>Design:</b> dark background, golden details, large photos."]),
        chips=["HTML · CSS · JS", "Admin panel", "WhatsApp sifariş", "Vercel"],
        github=None, note=None,
    ),
]

E = html.escape

# Metric values and chips written in Azerbaijani get their own English text; Russian comes from ru.py.
LOCAL_EN = {"₼ 2 mlrd": "₼ 2 bn", "30 san": "30 sec", "1 klik": "1 click", "3 dil": "3 languages", "11 növ": "11 kinds",
            "WhatsApp sifariş": "WhatsApp orders", "Mobil uyğun": "Mobile-friendly", "3D qalereya": "3D gallery", ".az domen": ".az domain",
            "Karusel torna emalı sexi": "Vertical lathe workshop", "Telman Əzizov": "Telman Azizov",
            "Kamal": "Kamal", "Baxtiyar": "Bakhtiyar"}


# Each language is its own set of pages: Azerbaijani at the root, English under /en/, Russian under /ru/.
LANGS = ("az", "en", "ru")
LANG = "az"  # language of the pages being built right now (set in __main__)
LOCALE = {"az": "az_AZ", "en": "en_US", "ru": "ru_RU"}


def LP(lang=None):
    """URL prefix of a language: "" for Azerbaijani, "/en" or "/ru" for the others."""
    lang = lang or LANG
    return "" if lang == "az" else "/" + lang


def X(az, en):
    """Plain text in the current page language. Russian comes from ru.py (looked up on every pass,
    so a missing translation always fails the build)."""
    ru = R(en)
    return az if LANG == "az" else en if LANG == "en" else ru


def L(text, tag="span", cls=""):
    """A short label in the page language, or as-is when it reads the same everywhere."""
    if text in LOCAL_EN:
        return T(E(text), E(LOCAL_EN[text]), tag, cls)
    return f'<{tag} class="{cls}">{E(text)}</{tag}>' if cls else E(text)


def T(az, en, tag="span", cls=""):
    """Text in the current page language, wrapped in a tag."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}>{X(az, en)}</{tag}>'


ARTICLE_COLORS = ("#34f5b0", "#5b8cff")


def colour_classes() -> str:
    """Each project's two accent colours as a class (.pc-<slug>). The pages use these classes, not style=""
    attributes, so the CSP needs no 'unsafe-inline' for styles: the <style> blocks are allowed by hash."""
    rows = [f".pc-{p['slug']}{{--c1:{p['c1']};--c2:{p['c2']}}}" for p in P]
    rows.append(f".pc-article{{--c1:{ARTICLE_COLORS[0]};--c2:{ARTICLE_COLORS[1]}}}")
    return "\n".join(rows)


def font_url(name):
    """/fonts/<name> with a content hash: the fonts are cached as immutable, and subset_fonts.py re-cuts
    them under the same name, so the URL must change whenever the file does."""
    import hashlib
    with open(os.path.join(ROOT, "fonts", name), "rb") as f:
        return f"/fonts/{name}?v={hashlib.sha1(f.read()).hexdigest()[:10]}"


def asset_url(name):
    """/assets/<name> with a content hash, so a changed script reaches returning visitors at once
    (assets are cached as immutable; build_js runs before any page is written)."""
    import hashlib
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return f"/assets/{name}?v={hashlib.sha1(f.read()).hexdigest()[:10]}"


def css(*names):
    """Stylesheets inlined into the page: no render-blocking CSS request. The source files stay in assets/."""
    import re
    parts = []
    for n in names:
        with open(os.path.join(ROOT, "assets", n), encoding="utf-8") as f:
            text = f.read().strip()
        if n == "fonts.css":
            text = re.sub(r"url\(/fonts/([\w.-]+\.woff2)\)", lambda m: f"url({font_url(m.group(1))})", text)
        parts.append(text)
        if n == "site.css":
            parts.append(colour_classes())
    return "<style>\n" + "\n".join(parts) + "\n</style>\n"


def short(text, limit=160):
    """A meta description that search results show whole: the longest run of full sentences that fits,
    otherwise cut at a word and end with an ellipsis."""
    if len(text) <= limit:
        return text
    cut = text[:limit]
    end = max(cut.rfind(". "), cut.rfind(": "))
    if end >= 90:
        return cut[:end + 1].rstrip(":") if cut[end] == "." else cut[:end]
    return cut[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:—– ") + "…"


def head(title, desc, path, og, alternates=True, canonical=None, noindex=False):
    """<head> of a page. path is the page's path inside a language, e.g. "/" or "/p/provguard.html".
    alternates adds hreflang links to the same page in the other languages."""
    desc = short(desc)
    url = CANON + LP() + path if canonical is None else canonical
    og_url = f'<meta property="og:url" content="{url}">\n' if url else ""
    # Russian headings are set in Unbounded's Cyrillic cut: fetch it early so they don't swap late
    cyr_preload = (f'<link rel="preload" href="{font_url("unbounded-cyrillic.woff2")}" as="font" type="font/woff2" crossorigin>\n'
                   if LANG == "ru" else "")
    links = f'<link rel="canonical" href="{url}">\n' if url else ""
    if noindex:
        links = '<meta name="robots" content="noindex">\n' + links
    if alternates:
        links += "".join(f'<link rel="alternate" hreflang="{l}" href="{CANON}{LP(l)}{path}">\n' for l in LANGS)
        links += f'<link rel="alternate" hreflang="x-default" href="{CANON}{path}">\n'
    return f"""<!doctype html>
<html lang="{LANG}" data-lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{links}<meta property="og:type" content="website">
<meta property="og:locale" content="{LOCALE[LANG]}">
{"".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' + chr(10) for l in LANGS if l != LANG) if alternates else ""}<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
{og_url}<meta property="og:site_name" content="ayfar">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/{og}">
<meta name="theme-color" content="#05070b">
<meta name="google-site-verification" content="9FHzK0T2MlxLEmw8k1gnPzawKyXvbkJhKm1MKYsDFh4" />
<meta name="msvalidate.01" content="071B769B591B43B1773023FFFF98515D" />
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%2305070b'/%3E%3Ccircle cx='32' cy='32' r='17' fill='none' stroke='%2334f5b0' stroke-width='5'/%3E%3Ccircle cx='32' cy='32' r='5' fill='%23ff4fd8'/%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="{font_url("unbounded-latin.woff2")}" as="font" type="font/woff2" crossorigin>
{cyr_preload}<link rel="preload" href="{font_url("space-grotesk-latin.woff2")}" as="font" type="font/woff2" crossorigin>
<script>
document.documentElement.classList.add('js');
try{{if(localStorage.getItem('still')==='1')document.documentElement.classList.add('still')}}catch(e){{}}
setTimeout(function(){{var b=document.body;if(!b)return;b.classList.add('ready');document.querySelectorAll('.reveal').forEach(function(e){{e.classList.add('in')}});}},5000);
</script>
{css("fonts.css", "site.css")}<script src="{asset_url("site.js")}" defer></script>
"""


def chrome_bits(path="/"):
    """Header, menus and dialogs. path is the current page inside its language, so the
    AZ / EN / RU switch links to the same page in the other language."""
    home_href = LP() + "/"
    langs = "".join(
        f'<a href="{LP(l)}{path}" hreflang="{l}" lang="{l}" data-nav' + (' aria-current="page"' if l == LANG else "") + f'>{l.upper()}</a>'
        for l in LANGS)
    return f"""<a class="skip" href="#main">{T("Məzmuna keç", "Skip to content")}</a>
<div id="curtain" aria-hidden="true"><b>ayfar</b></div>
<canvas id="net" aria-hidden="true"></canvas>
<div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="grain" aria-hidden="true"></div>
<div class="cur-dot" aria-hidden="true"></div>
<div class="cur-ring" aria-hidden="true"><span class="lbl">{X("AÇ", "OPEN")}</span></div>
<div id="progress"></div>
<header class="top" id="hdr">
  <div class="bar">
    <a class="logo" href="{home_href}" data-nav><span class="dot"></span>ayfar</a>
    <nav class="links" aria-label="{X("Əsas menyu", "Main")}">
      <a href="{home_href}#projects" data-nav>{T("Layihələr", "Projects")}</a>
      <a href="{home_href}#services" data-nav>{T("Xidmətlər", "Services")}</a>
      <a href="{home_href}#about" data-nav>{T("Haqqımda", "About")}</a>
      <a href="{home_href}#contact" data-nav>{T("Əlaqə", "Contact")}</a>
      <button type="button" class="msg-open" data-msg-open>✉ {T("Mesaj yaz", "Message")}</button>
    </nav>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="mnav"><span class="sr">{T("Menyu", "Menu")}</span><i></i><i></i></button>
    <nav class="lang" aria-label="{X("Dil", "Language")}">
      <span class="pill"></span>{langs}
    </nav>
  </div>
  <nav class="mnav" id="mnav" aria-label="{X("Menyu", "Menu")}">
    <a href="{home_href}#projects" data-nav>{T("Layihələr", "Projects")}</a>
    <a href="{home_href}#services" data-nav>{T("Xidmətlər", "Services")}</a>
    <a href="{home_href}#about" data-nav>{T("Haqqımda", "About")}</a>
    <a href="{home_href}#contact" data-nav>{T("Əlaqə", "Contact")}</a>
    <button type="button" class="mnav-msg" data-msg-open>✉ {T("Saytdan mesaj yaz", "Send a message")}</button>
    <a class="mnav-wa" href="{wa_order()}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp · {PHONE_SHOW}</span></a>
  </nav>
</header>
{message_dialog()}
<aside class="wa-wrap" aria-label="WhatsApp"><a class="wa-float" href="{wa_order()}" target="_blank" rel="noopener" aria-label="WhatsApp: {X("Yazın", "Message")}">{WA_SVG}<span>{T("Yazın", "Message")}</span></a></aside>
"""


WA_SVG = '<svg viewBox="0 0 32 32" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 6.9L3 29l6.5-2c1.9 1 4.1 1.6 6.5 1.6 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.3c-2.1 0-4.1-.6-5.8-1.7l-.4-.3-3.9 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.9-3.9-1.9-6.1C4.9 9.8 9.9 5 16 5s11.1 4.8 11.1 10.8S22.1 26.3 16 26.3zm6.1-8c-.3-.2-2-1-2.3-1.1-.3-.1-.5-.2-.8.2-.2.3-.9 1.1-1.1 1.3-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.7-1.7-1-.9-1.7-2-1.9-2.3-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.5c-.3-.7-.6-.6-.8-.6h-.7c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.3 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 2-.8 2.2-1.6.3-.8.3-1.4.2-1.6-.1-.1-.3-.2-.6-.4z"/></svg>'


def message_dialog():
    return f"""<dialog class="msg-dlg" id="msgDlg" aria-labelledby="msgTitle">
  <form class="msg-form" id="msgForm" action="{MESSAGE_FORM}" method="POST">
    <button type="button" class="msg-x" data-msg-close aria-label="{X("Bağla", "Close")}">×</button>
    <div class="sec-num">{T("MESAJ", "MESSAGE")}</div>
    {T("Mənə yazın", "Write to me", "h2")}
    {T("Mesajınızı yalnız mən görürəm. Cavabı göstərdiyiniz telefon və ya e-poçta yazacam.", "Only I see your message. I will reply to the phone or e-mail you give.", "p", "msg-lead")}
    <label for="msgName">{T("Adınız", "Your name")}</label>
    <input id="msgName" name="name" type="text" autocomplete="name" maxlength="80" required>
    <label for="msgContact">{T("Telefon, WhatsApp və ya e-poçt", "Phone, WhatsApp or e-mail")}</label>
    <input id="msgContact" name="contact" type="text" autocomplete="on" maxlength="120" required>
    <label for="msgText">{T("Mesajınız", "Your message")}</label>
    <textarea id="msgText" name="message" rows="5" maxlength="2000" required></textarea>
    <input type="hidden" name="_subject" value="ayfar.dev — yeni mesaj">
    <input type="text" name="_gotcha" class="msg-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <button class="btn primary" type="submit"><span class="msg-go">{T("Göndər", "Send")}</span><span class="msg-wait">{T("Göndərilir…", "Sending…")}</span></button>
    <div class="msg-status" aria-live="polite"></div>
  </form>
</dialog>
<dialog class="photo-dlg" id="photoDlg" aria-label="{X("Ziya Əzizov", "Ziya Azizov")}">
  <button type="button" class="msg-x" data-photo-close aria-label="{X("Bağla", "Close")}">×</button>
  <img alt="" width="900" height="900" decoding="async">
</dialog>"""


SKILLS = ["Python", "JavaScript", "HTML5 · CSS", "Canvas", "PyTorch", "FastAPI", "Game dev", "C++", "Assembly", "Linux", "Docker", "Vercel"]


def footer():
    return f"""<footer><div class="wrap">© <span data-year>2026</span> ayfar · {T("Ziya Əzizov", "Ziya Azizov")} · <a href="tel:{PHONE}">{PHONE_SHOW}</a> · {T("Bakıda hazırlanıb", "Made in Baku")} · <button type="button" class="still-btn" data-still aria-pressed="false">{T("Animasiyaları dayandır", "Pause animations")}</button></div></footer>"""


def scene(kind):
    if kind == "metro":
        return """<div class="scene metro" aria-hidden="true">
  <svg viewBox="0 0 600 420" preserveAspectRatio="xMidYMid slice">
    <defs><radialGradient id="tg"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#ff4fd8" stop-opacity="0"/></radialGradient></defs>
    <path class="track2" d="M40 330 L160 330 L230 260 L360 260 L430 190 L560 190"/>
    <path id="mpath" class="track" d="M40 300 L150 300 L220 230 L350 230 L420 160 L560 160"/>
    <g><circle class="coin" cx="95" cy="300" r="5"/><circle class="coin d1" cx="185" cy="265" r="5"/><circle class="coin d2" cx="285" cy="230" r="5"/><circle class="coin d3" cx="385" cy="195" r="5"/><circle class="coin d4" cx="490" cy="160" r="5"/></g>
    <circle class="st" cx="40" cy="300" r="9"/><circle class="st" cx="150" cy="300" r="9"/><circle class="st" cx="220" cy="230" r="9"/><circle class="st" cx="350" cy="230" r="9"/><circle class="st" cx="420" cy="160" r="9"/><circle class="st" cx="560" cy="160" r="9"/>
    <text class="stl" x="48" y="330" text-anchor="middle">İçərişəhər</text><text class="stl" x="150" y="330" text-anchor="middle">28 May</text><text class="stl" x="220" y="212" text-anchor="middle">Nərimanov</text><text class="stl" x="350" y="258" text-anchor="middle">Koroğlu</text><text class="stl" x="420" y="142" text-anchor="middle">Əhmədli</text><text class="stl" x="540" y="142" text-anchor="middle">Həzi Aslanov</text>
    <g><circle r="26" fill="url(#tg)" opacity=".55"/><rect x="-24" y="-9" width="48" height="18" rx="7" fill="#fff"/><rect x="-24" y="-2" width="48" height="5" fill="#e5394a"/><rect x="12" y="-6" width="9" height="5" rx="1.5" fill="#1b2230"/>
      <animateMotion dur="7s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;.85;1" calcMode="linear"><mpath href="#mpath"/></animateMotion></g>
  </svg>
  <div class="hud"><div class="cash">₼ <span>0</span></div><div class="spd"><span>0</span> """ + X("KM/S", "KM/H") + """</div></div>
  <div class="title"><small>★ BAKI · METRO ★</small>METRO<br>TYCOON</div>
</div>"""
    if kind == "nids":
        return """<div class="chrome"><i></i><i></i><i></i><b>ai-nids-adversarial-benchmark-publi.vercel.app</b></div>
<div class="scene nids" aria-hidden="true">
  <div class="cap"><span>DETECTION RATE</span><b>PGD ε = 0.5</b></div>
  <div class="bars"><div class="grp"><div class="bar"></div><div class="bar atk"></div></div><div class="grp"><div class="bar"></div><div class="bar atk"></div></div><div class="grp"><div class="bar"></div><div class="bar atk"></div></div><div class="grp"><div class="bar"></div><div class="bar atk"></div></div></div>
  <div class="lbls"><span>MLP</span><span>CNN</span><span>MLP·U</span><span>CNN·U</span></div>
  <div class="legend"><span><i></i>clean</span><span><i class="o"></i>attacked</span></div>
</div>"""
    return """<div class="chrome"><i></i><i></i><i></i><b>saytyoxla.vercel.app</b></div>
<div class="scene yox" aria-hidden="true">
  <div class="gauge"><svg viewBox="0 0 140 140"><defs><linearGradient id="gg" x1="0" x2="1"><stop offset="0" stop-color="#34f5b0"/><stop offset="1" stop-color="#5b8cff"/></linearGradient></defs><circle class="trk" cx="70" cy="70" r="60"/><circle class="val" cx="70" cy="70" r="60"/></svg>
    <div class="g"><div><b>A</b><small>87 / 100</small></div></div></div>
  <div class="checks"><div><i>✓</i>HTTPS</div><div><i>✓</i>SSL_DAYS</div><div><i>✓</i>HSTS</div><div><i class="w">!</i>DMARC</div><div><i>✓</i>Mobile</div></div>
</div>""".replace("SSL_DAYS", X("SSL · 84 gün", "SSL · 84 days"))


def reel_srcset(base, i):
    return f"/img/{base}-{i}-m.webp?v={V} 720w, /img/{base}-{i}-s.webp?v={V} 960w, /img/{base}-{i}.webp?v={V} 1920w"


HERO_SIZES = "min(1170px, calc(100vw - 34px))"

IMG_SLUG = {"provguard": "provguard", "prompt-injection-detector": "detector", "graphguard-iot": "graphguard",
            "agent-audit": "agentaudit", "bathshop": "bathshop", "mexaniki-emal": "mexaniki", "mansia": "mansia",
            "pharmaris": "pharmaris", "inci-jewellery": "inci"}


def media_fixed(p, badges=True, sizes="(min-width: 900px) 560px, 100vw", hero=False):
    """hero: the media is the first thing on the page. Its first image is the LCP and loads right away; the
    other screenshots only show once the reel moves, so site.js loads them after the page (data-src)."""
    kind, val = p["media"]
    if kind == "reel":
        base = IMG_SLUG[p["slug"]]
        alt = E(X(*p["name"])) + " — " + X("ekran görüntüsü", "screenshot")
        imgs = "".join(
            (f'<img data-src="/img/{base}-{i}-s.webp?v={V}" data-srcset="{reel_srcset(base, i)}" ' if hero and i > 1 else
             f'<img src="/img/{base}-{i}-s.webp?v={V}" srcset="{reel_srcset(base, i)}" ')
            + f'sizes="{sizes}" width="1920" height="1200" alt="{alt} {i}" '
            + ('fetchpriority="high">' if hero and i == 1 else 'loading="lazy" decoding="async">')
            for i in range(1, val + 1))
        inner = f'<div class="chrome"><i></i><i></i><i></i><b>{E(p["show"])}</b></div><div class="reel n{val}"><div class="strip">{imgs}</div></div><span class="rec">LIVE</span>'
    else:
        inner = scene(val)
    b = ""
    if badges:
        st = T("canlı", "live") if p["status"] == "on" else T("müvəqqəti dayanıb", "offline for now")
        b = f'<div class="badge"><span class="tag {p["cat"]}">{T(*p["tag"])}</span><span class="tag {p["status"]}">{st}</span></div>'
    return f'<div class="media pc-{p["slug"]}">{inner}{b}</div>'


FAQ = [('Ayfar kimdir?', 'Who is ayfar?', 'Ayfar — Ziya Əzizovun internetdəki ləqəbidir. Ziya Bakıdan olan proqramlaşdırma, kibertəhlükəsizlik və süni intellekt mühəndisidir; saytlar, oyunlar və tədqiqat layihələri hazırlayır.', 'Ayfar is the online name of Ziya Azizov, a programming, cybersecurity and AI engineer from Baku who builds websites, games and research projects.'), ('Ziya Əzizov nə ilə məşğuldur?', 'What does Ziya Azizov do?', 'Kibertəhlükəsizlik və süni intellekt üzrə tədqiqatlar aparır (ProvGuard, Prompt Injection Detector Benchmark, GraphGuard IoT), bizneslər üçün saytlar (bathshop.az, karusel torna emalı) və oyunlar (Metro Tycoon) hazırlayır.', 'He does cybersecurity and AI research (ProvGuard, Prompt Injection Detector Benchmark, GraphGuard IoT) and builds business websites (bathshop.az, a lathe workshop site) and games (Metro Tycoon).'), ('Ziya Əzizov harada təhsil alıb?', 'Where did Ziya Azizov study?', 'Bakalavr təhsilini ADNSU-da Mexatronika və Robototexnika üzrə alıb. Hazırda Bakı Ali Neft Məktəbində (BHOS) texniki sistemlərdə idarəetmə üzrə magistraturada oxuyur.', "He holds a bachelor's in Mechatronics and Robotics from ASOIU and is now a master's student in control in technical systems at Baku Higher Oil School (BHOS)."), ('Ziya Əzizovla necə əlaqə saxlamaq olar?', 'How can I contact Ziya Azizov?', 'WhatsApp və ya zəng (+994 77 217 23 58), e-poçt (ziyaazizov9@gmail.com), Instagram (@ayfar.web), Facebook, LinkedIn və ya GitHub vasitəsilə əlaqə saxlaya bilərsiniz.', 'By WhatsApp or phone (+994 77 217 23 58), e-mail (ziyaazizov9@gmail.com), Instagram (@ayfar.web), Facebook, LinkedIn or GitHub.'),
       ('Bu sayt Ayfar Otomotiv şirkətinə aiddir?', 'Is ayfar the same as Ayfar Otomotiv?', 'Xeyr. Ayfar — bakılı mühəndis Ziya Əzizovun şəxsi brendidir: saytlar, oyunlar və kibertəhlükəsizlik layihələri. Türkiyədəki avtomobil hissələri istehsalçısı Ayfar Otomotiv ilə heç bir əlaqəsi yoxdur.', 'No. ayfar is the personal brand of Ziya Azizov, an engineer from Baku who builds websites, games and cybersecurity projects. It has no connection to Ayfar Otomotiv, the Turkish auto parts manufacturer.'),
       ('Ziya Əzizovdan sayt sifariş etmək olar?', 'Can I order a website from Ziya Azizov?', 'Bəli. Landing page, biznes saytı və onlayn mağaza hazırlayır. WhatsApp-a (+994 77 217 23 58) yazın, pulsuz qiymət təklifi göndərsin.', 'Yes. He builds landing pages, business websites and online shops. Message him on WhatsApp (+994 77 217 23 58) for a free quote.'),
       ('Bakıda sayt sifarişi necə verilir?', 'How do I order a website in Baku?', 'WhatsApp-a (+994 77 217 23 58) biznesinizi və nə istədiyinizi qısaca yazın. Ziya pulsuz plan, müddət və qiymət təklifi göndərir, saytı hazırlayır, domen və hostinqi qurur. Sonra sayt Google-da görünməyə başlayır.', 'Message +994 77 217 23 58 on WhatsApp with a few words about your business and what you need. Ziya sends a free plan, timeline and price, builds the site and sets up the domain and hosting. Then the site starts showing up on Google.')]


def faq_html():
    return "".join(f"""
        <details class="qa reveal">
          <summary>{T(qa, qe)}<i></i></summary>
          {T(aa, ae, "p")}
        </details>""" for qa, qe, aa, ae in FAQ)


def schema():
    import json
    person = {
        "@context": "https://schema.org", "@type": "Person", "@id": CANON + "/#ziya",
        "name": "Ziya Əzizov", "alternateName": ["ayfar", "Ziya Azizov", "Ziya Ezizov"],
        "url": CANON + "/",
        "image": {"@type": "ImageObject", "url": SITE + "/img/ziya-azizov-ayfar.jpg", "width": 900, "height": 900,
                  "caption": X("Ziya Əzizov (ayfar), veb developer və kibertəhlükəsizlik mühəndisi, Bakı", "Ziya Azizov (ayfar), web developer and cybersecurity engineer, Baku"),
                  "creditText": "Ziya Əzizov", "creator": {"@id": CANON + "/#ziya"}, "copyrightNotice": "© Ziya Əzizov"},
        "telephone": PHONE, "email": EMAIL,
        "jobTitle": X("Proqramlaşdırma, kibertəhlükəsizlik və süni intellekt mühəndisi", "AI Security Engineer and Web Developer"),
        "address": {"@type": "PostalAddress", "addressLocality": "Bakı", "addressCountry": "AZ"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Azərbaycan Dövlət Neft və Sənaye Universiteti"},
        "affiliation": {"@type": "CollegeOrUniversity", "name": "Bakı Ali Neft Məktəbi"},
        "knowsAbout": [X("Proqramlaşdırma", "Programming"), X("Kibertəhlükəsizlik", "Cybersecurity"), X("Süni intellekt", "Artificial intelligence"), X("Veb saytlar", "Websites"), X("Oyun hazırlama", "Game development")],
        "sameAs": ["https://www.linkedin.com/in/ziyaazizov", INSTAGRAM, FACEBOOK, YOUTUBE, X_URL, "https://github.com/ziko-asm", "https://siloveu.itch.io"],
    }
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "ayfar", "url": CANON + LP() + "/",
            "inLanguage": ["az", "en", "ru"], "publisher": {"@id": CANON + "/#ziya"}}
    service = {
        "@context": "https://schema.org", "@type": "ProfessionalService", "@id": CANON + "/#ayfar",
        "name": "ayfar", "alternateName": "ayfar — veb sayt hazırlanması",
        "description": X("Bakıda bizneslər üçün landing page, korporativ sayt və onlayn mağaza hazırlanması. Ziya Əzizov.", "Landing pages, company websites and online shops for businesses in Baku. Ziya Azizov."),
        "url": CANON + LP() + "/", "logo": SITE + "/img/icon-512.png", "image": SITE + "/img/og/home.jpg",
        "telephone": PHONE, "email": EMAIL, "founder": {"@id": CANON + "/#ziya"},
        "areaServed": {"@type": "City", "name": "Bakı"},
        "address": {"@type": "PostalAddress", "addressLocality": "Bakı", "addressCountry": "AZ"},
        "knowsLanguage": ["az", "en", "ru"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Xidmətlər", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"][0], "description": s["desc"][0]}}
            for s in SERVICES]},
        "sameAs": [INSTAGRAM, FACEBOOK, YOUTUBE, X_URL, "https://www.linkedin.com/in/ziyaazizov", "https://github.com/ziko-asm"],
    }
    faqp = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": X(qa, qe), "acceptedAnswer": {"@type": "Answer", "text": X(aa, ae)}}
        for qa, qe, aa, ae in FAQ]}
    return "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (person, site, service, faqp))


LASTMOD = "2026-12-25"  # bump when content changes


def llms_txt():
    lines = [
        "# ayfar",
        "",
        "> ayfar is the online name and personal brand of Ziya Azizov (Ziya Əzizov), an engineer from Baku, Azerbaijan "
        "(born 2005) working in programming, cybersecurity and AI. He builds websites for businesses, games and security "
        "research tools. Not related to Ayfar Otomotiv (Turkey).",
        "",
        "ayfar — Bakıdan olan mühəndis Ziya Əzizovun brendidir. Bizneslər üçün saytlar (landing page, korporativ sayt, "
        "onlayn mağaza), oyunlar və kibertəhlükəsizlik layihələri hazırlayır.",
        "",
        f"Contact / Əlaqə: WhatsApp and phone {PHONE}, e-mail {EMAIL}",
        "",
        "## Services / Xidmətlər",
        "",
    ]
    lines += [f"- {s['name'][1]} ({s['name'][0]}): {s['desc'][1]}" for s in SERVICES]
    lines += ["", "## Projects / Layihələr", ""]
    lines += [f"- [{p['name'][1]}]({CANON}/p/{p['slug']}.html): {p['summary'][1]} Live: {p['url']}" for p in P]
    lines += ["", "## Articles", ""]
    lines += [f"- [{a['title']}]({CANON}/articles/{a['slug']}.html): {a['desc']}" for a in ARTICLES]
    lines += ["", "## Links", "",
              f"- [Home]({CANON}/)", f"- [Home in English]({CANON}/en/)", f"- [Главная на русском]({CANON}/ru/)",
              f"- [Services]({CANON}/#services)", f"- [About]({CANON}/#about)",
              "- [GitHub](https://github.com/ziko-asm)", "- [LinkedIn](https://www.linkedin.com/in/ziyaazizov)", ""]
    return "\n".join(lines)


def build_seo_files():
    photo = f"<image:image><image:loc>{SITE}/img/ziya-azizov-ayfar.jpg</image:loc></image:image>"
    rows = []
    for path in ["/"] + [f"/p/{p['slug']}.html" for p in P]:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{CANON}{LP(l)}{path}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{CANON}{path}"/>'
        for l in LANGS:
            rows.append(f"  <url><loc>{CANON}{LP(l)}{path}</loc><lastmod>{LASTMOD}</lastmod>{alts}{photo if path == '/' else ''}</url>")
    for a in ARTICLES:  # one canonical URL per article (the text is English in every language)
        rows.append(f"  <url><loc>{CANON}/articles/{a['slug']}.html</loc><lastmod>{max(LASTMOD, a['date'])}</lastmod></url>")
    xml = "\n".join(rows)
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(llms_txt())
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{xml}\n</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {CANON}/sitemap.xml\n")


def sec_no(base):
    """Sections after services move down by one when the reviews section is shown."""
    return f"{(base + 1 if REVIEWS else base):02d}"


CV_PDF = "/cv/Ziya_Azizov_CV.pdf"

# English hero: recruiters should see the role in the first seconds
HERO_EN = ('<p class="tagline reveal-hero d1">AI security engineer &amp; web developer.</p>\n'
           '    <p class="lead reveal-hero d2">I build defences for AI agents and secure websites for businesses. '
           'ProvGuard, my prompt-injection defence, stopped 144/144 AgentDojo banking attacks. '
           'Scroll on to the projects; the metro game is at the end of the page.</p>')


def game_to_end(page):
    """English page: the metro mini game moves from the hero to just before the contact section,
    so recruiters see the role, the CV and the projects first."""
    start = page.index('    <div class="mgame reveal-hero d3" id="gameWrap">')
    end = page.index('    <div class="cta reveal-hero d4">', start)
    game = page[start:end].rstrip() + "\n"
    page = page[:start] + page[end:]
    block = f"""  <section id="play">
    <div class="wrap">
      <div class="sec-head reveal"><div><div class="sec-num">GAME</div><h2>Take a break: drive the Baku metro</h2></div></div>
{game.replace('class="mgame reveal-hero d3"', 'class="mgame reveal"')}      <p class="play-note reveal">A small version of <a href="https://siloveu.itch.io/metro-tycoon" target="_blank" rel="noopener">Metro Tycoon</a>, my browser game.</p>
    </div>
  </section>

"""
    anchor = '  <section id="contact">'
    i = page.index(anchor)
    return page[:i] + block + page[i:]


def home_order():
    """Project order on the home page. English readers are mostly recruiters: AI security first, the game last."""
    if LANG != "en":
        return P
    first = [p for p in P if p["cat"] == "research"] + [p for p in P if p["cat"] == "service"]
    return first + [p for p in P if p["cat"] == "web"] + [p for p in P if p["cat"] == "game"]


def hire_html():
    """For recruiters: what roles, where, and the CV. English page only, so clients in Baku are not confused."""
    if LANG != "en":
        return ""
    return f"""<div class="hire">
            <p><b>Open to roles:</b> AI security engineer, security engineer, ML engineer, full-stack developer.
            Remote, or relocation (United States, Finland, Norway).</p>
            <div class="row">
              <a class="btn primary small magnet" href="{CV_PDF}" target="_blank" rel="noopener">Download CV (PDF) <span class="arr">↓</span></a>
              <a class="btn small magnet" href="mailto:{EMAIL}">✉ {EMAIL}</a>
              <a class="btn small magnet" href="https://www.linkedin.com/in/ziyaazizov" target="_blank" rel="noopener">LinkedIn <span class="arr">→</span></a>
              <a class="btn small magnet" href="https://github.com/ziko-asm" target="_blank" rel="noopener">GitHub <span class="arr">→</span></a>
            </div>
          </div>"""


def services_html():
    cards = []
    for s in SERVICES:
        price = T(*s["price"]) if s["price"] else T("Qiymət layihəyə görə", "Price on request")
        feats = "".join(f"<li>{X(a, e)}</li>" for a, e in zip(*s["feats"]))
        cards.append(f"""
        <article class="svc reveal">
          <div class="svc-ic" aria-hidden="true">{s['icon']}</div>
          <h3>{T(*s['name'])}</h3>
          {T(s['desc'][0], s['desc'][1], 'p')}
          <ul>{feats}</ul>
          <div class="svc-price">{price}</div>
          <a class="btn small magnet" href="{wa_order()}" target="_blank" rel="noopener">{T("Təklif al", "Get a quote")} <span class="arr">→</span></a>
        </article>""")
    steps = "".join(f"""
        <li class="step reveal"><b>{n:02d}</b><h4>{T(*t)}</h4>{T(d[0], d[1], 'p')}</li>""" for n, (t, d) in enumerate(STEPS, 1))
    return f"""
  <section id="services">
    <div class="wrap">
      <div class="sec-head reveal"><div><div class="sec-num">02 — {T("XİDMƏTLƏR", "SERVICES")}</div><h2>{T("Sayt sifarişi Bakıda", "Website development in Baku")}</h2></div></div>
      {T("Bakıda bizneslər üçün sayt hazırlayıram: sürətli, müasir və mobilə uyğun. Yuxarıdakı bathshop.az, MANSIA və torna sexi saytları bu işlərdəndir.", "I build websites for businesses in Baku: fast, modern and mobile-friendly. bathshop.az, MANSIA and the lathe workshop site above are examples.", "p", "svc-lead reveal")}
      {scan_html()}
      <div class="svc-grid">{''.join(cards)}
      </div>
      <h3 class="sec-num steps-h reveal">{T("NECƏ İŞLƏYİRƏM", "HOW I WORK")}</h3>
      <ol class="steps">{steps}
      </ol>
      <div class="svc-cta reveal">
        <a class="btn primary magnet" href="{wa_order()}" target="_blank" rel="noopener">{WA_SVG}<span>{T("WhatsApp-a yaz", "Message on WhatsApp")}</span></a>
        <a class="btn magnet" href="tel:{PHONE}">📞 <span>{PHONE_SHOW}</span></a>
      </div>
    </div>
  </section>"""


def scan_html():
    """Live site check powered by SaytYoxla (results come from its API; see assets/home.js)."""
    return f"""<div class="scan reveal" id="scan">
        <div class="scan-intro">
          <div class="sec-num">{T("PULSUZ YOXLAMA", "FREE CHECK")}</div>
          {T("Saytınız neçə bal alır?", "How does your site score?", "h3")}
          {T('Ünvanı yazın: təhlükəsizlik, sürət, mobil uyğunluq və Google görünüşü bir neçə saniyəyə yoxlanılır. Yoxlamanı mənim hazırladığım <a href="' + SCAN_SITE + '" target="_blank" rel="noopener">SaytYoxla</a> aparır.',
             'Enter an address: security, speed, mobile readiness and Google visibility are checked in seconds. The check runs on <a href="' + SCAN_SITE + '" target="_blank" rel="noopener">SaytYoxla</a>, a tool I built.', "p")}
        </div>
        <form class="scan-form" id="scanForm" data-api="{SCAN_API}" data-site="{SCAN_SITE}" data-wa="{WA}" novalidate>
          <label class="sr" for="scanUrl">{T("Saytın ünvanı", "Website address")}</label>
          <input id="scanUrl" name="url" type="text" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" maxlength="300" placeholder="example.az" required>
          <button class="btn primary" type="submit"><span class="scan-go">{T("Yoxla", "Check")}</span><span class="scan-wait">{T("Yoxlanılır…", "Checking…")}</span></button>
        </form>
        <div class="scan-out" id="scanOut" aria-live="polite"></div>
      </div>"""


def reviews_html():
    if not REVIEWS:
        return ""
    cards = "".join(f"""
        <figure class="rev reveal"><blockquote>{T(qa, qe, 'p')}</blockquote><figcaption><b>{L(n)}</b>{L(b, "span", "rb")}</figcaption></figure>"""
                    for qa, qe, n, b in REVIEWS)
    return f"""
  <section id="reviews">
    <div class="wrap">
      <div class="sec-head reveal"><div><div class="sec-num">03 — {T("RƏYLƏR", "REVIEWS")}</div><h2>{T("Müştərilər deyir", "What clients say")}</h2></div></div>
      <div class="rev-grid">{cards}
      </div>
      <div class="rev-cta reveal"><a class="btn small magnet" href="{GOOGLE_REVIEW}" target="_blank" rel="noopener">⭐ {T("Google-da rəy yazın", "Leave a review on Google")} <span class="arr">↗</span></a></div>
    </div>
  </section>"""

SEC_CHECKS = [
    # (grade, title az/en, detail az/en, report URL or None)
    ("A+", ("SSL / TLS şifrələməsi", "SSL / TLS encryption"),
     ("Qualys SSL Labs · TLS 1.3 · post-kvant açar mübadiləsi", "Qualys SSL Labs · TLS 1.3 · post-quantum key exchange"),
     "https://www.ssllabs.com/ssltest/analyze.html?d=ayfar.dev"),
    ("A+", ("Təhlükəsizlik başlıqları", "Security headers"),
     ("CSP · HSTS · X-Frame-Options · COOP/COEP", "CSP · HSTS · X-Frame-Options · COOP/COEP"),
     "https://securityheaders.com/?q=ayfar.dev&followRedirects=on"),
    ("100", ("Performans", "Performance"),
     ("Google PageSpeed · mobil və desktop", "Google PageSpeed · phone and desktop"),
     "https://pagespeed.web.dev/analysis?url=https%3A%2F%2Fayfar.dev%2F"),
    ("0", ("Yüksək riskli boşluq", "High-risk findings"),
     ("OWASP ZAP skaneri · noyabr 2026", "OWASP ZAP scan · November 2026"),
     None),
]


def security_html():
    """The site's own security results, with links to the live reports so a visitor can check them."""
    cards = []
    for grade, title, detail, url in SEC_CHECKS:
        body = f"""<b class="sg">{grade}</b>
          {T(*title, "h3")}
          {T(*detail, "p")}"""
        if url:
            cards.append(f"""
        <a class="sc reveal" href="{E(url)}" target="_blank" rel="noopener">
          <span class="sc-go" aria-hidden="true">↗</span>
          {body}
        </a>""")
        else:
            cards.append(f"""
        <div class="sc reveal">
          {body}
        </div>""")
    return f"""
  <section id="security">
    <div class="wrap">
      <div class="sec-head reveal"><div><div class="sec-num">{sec_no(3)} — {T("TƏHLÜKƏSİZLİK", "SECURITY")}</div><h2>{T("Yoxlanılıb, sübutu var", "Checked, with proof")}</h2></div></div>
      <p class="sec-tag reveal"><span class="dot"></span>{T("Son yoxlama: noyabr 2026 · klikləyin, yenidən yoxlayın", "Last checked November 2026 · click to re-run")}</p>
      {T("Kibertəhlükəsizlik mühəndisi kimi saytları təhlükəsizlik skanerlərindən keçirirəm. Bu sayt da istisna deyil: ilk üç nəticə açıq hesabatlara keçiddir.", "As a cybersecurity engineer, I run sites through security scanners. This one is no exception: the first three results link to public reports.", "p", "svc-lead reveal")}
      <div class="sc-grid">{''.join(cards)}
      </div>
      <p class="sc-foot reveal"><span>✓</span> {T('Boşluq tapmısınız? <a href="/.well-known/security.txt">security.txt</a> vasitəsilə xəbər verin.', 'Found a vulnerability? Report it via <a href="/.well-known/security.txt">security.txt</a>.')}</p>
    </div>
  </section>"""


def build_index():
    n = len(P)
    counts = {k: sum(1 for p in P if p["cat"] == k) for k in CATS}
    slides = []
    for i, p in enumerate(home_order()):
        gh = f'<a class="btn small" href="{p["github"]}" target="_blank" rel="noopener">GitHub</a>' if p["github"] else ""
        slides.append(f"""
      <article class="slide pc-{p['slug']}" data-cat="{p['cat']}">
        <a class="slide-media tiltable" data-tilt="5" tabindex="-1" href="{LP()}/p/{p['slug']}.html" data-nav aria-label="{E(X(*p['name']))}">{media_fixed(p, sizes="(min-width: 900px) 620px, calc(100vw - 54px)")}</a>
        <div class="slide-body">
          <div class="slide-idx"><b>{i + 1:02d}</b> / {n:02d} · {T(*CATS[p['cat']])}</div>
          <h3{' class="long"' if max(len(w) + 2 * w.isupper() for n in p['name'] for w in n.split()) >= 11 or max(len(w) for n in p['name'] for w in n.split()) >= 10 or max(len(n) for n in p['name']) > 18 else ''}>{T(*p['name'])}</h3>
          <div class="url">{E(p['show'])}</div>
          {T(p['summary'][0], p['summary'][1], 'p', 'sum')}
          <div class="metric"><div class="v">{L(p['metric'][0])}</div>{T(p['metric'][1], p['metric'][2], 'div', 'd')}</div>
          <div class="slide-go">
            <a class="btn primary small magnet" href="{LP()}/p/{p['slug']}.html" data-nav>{T('Ətraflı', 'Details')}<span class="arr">→</span></a>
            <a class="btn small magnet" href="{p['url']}" target="_blank" rel="noopener">{T(*p['go'])} <span>↗</span></a>
            {gh}
          </div>
        </div>
      </article>""")
    chips = "".join(f'<button type="button" data-jump="{k}">{T(*v)}<span class="sr"> </span><sup>{counts[k]}</sup></button>' for k, v in CATS.items())

    # English is for recruiters and international readers; Azerbaijani and Russian are for clients in Baku
    title = ("Ziya Azizov — AI Security Engineer & Web Developer | ayfar" if LANG == "en" else
             X("Sayt sifarişi Bakıda — ayfar | Ziya Əzizov", "Website development in Baku — ayfar | Ziya Azizov"))
    desc = ("Ziya Azizov (ayfar): AI security engineer and web developer from Baku. ProvGuard stopped 144/144 "
            "AgentDojo banking attacks. Open to remote roles." if LANG == "en" else
            X("Bakıda sayt sifarişi: landing page, biznes saytı və onlayn mağaza. Ziya Əzizov (ayfar), veb developer və kibertəhlükəsizlik mühəndisi. Pulsuz qiymət təklifi.",
              "Website development in Baku: landing pages, business websites and online shops. Ziya Azizov (ayfar), web developer and cybersecurity engineer. Free quote."))
    page = head(title, desc,
                "/", "img/og/home.jpg")
    page += css("home.css") + f'<script src="{asset_url("home.js")}" defer></script>\n' + schema() + '</head>\n<body>\n'
    page += chrome_bits("/")
    page += f"""
<main id="main">
  <div class="wrap hero">
    <div class="eyebrow reveal-hero"><span class="live"></span>{"<span>Ziya Azizov · Baku · open to remote roles and relocation</span>" if LANG == "en" else T(f"Ziya Əzizov · Bakı · {n} canlı layihə", f"Ziya Azizov · Baku · {n} live projects")}</div>
    <h1 class="word" aria-label="ayfar"><span aria-hidden="true">a</span><span aria-hidden="true">y</span><span aria-hidden="true">f</span><span aria-hidden="true">a</span><span aria-hidden="true">r</span></h1>
    {HERO_EN if LANG == "en" else '<p class="tagline reveal-hero d1">' + T('Mən <span class="rot" data-words="saytlar|oyunlar|alətlər|layihələr">saytlar</span> yaradıram.', 'I build <span class="rot" data-words="websites|games|tools|projects">websites</span>.') + '</p>\n    ' + T("Hazırladığım bütün saytlar, alətlər, oyunlar və layihələr bu səhifədədir. Aşağıdakı metroda qatarı özünüz sürün, sonra layihələrə keçin.", "Every site, tool, game and project I've built is on this page. Drive the metro below yourself, then scroll on to the projects.", "p", "lead reveal-hero d2")}

    <div class="mgame reveal-hero d3" id="gameWrap">
      <canvas id="game" tabindex="-1" role="img" aria-label="{X("Mini metro oyunu: qaz üçün Boşluq və ya ↑ düyməsini basılı saxlayın, tormoz üçün buraxın", "Mini metro game: hold Space or ↑ to go, release to brake")}"></canvas>
      <div class="g-hud">
        <div class="cash">₼ <b id="gCash">0</b></div>
        <div><b id="gSpd">0</b> {X("KM/S", "KM/H")}</div>
        <div class="next">{T("Növbəti", "Next")}: <b id="gNext">—</b></div>
        <div class="best">{T("Rekord", "Best")}: <b id="gBest">0</b> ₼</div>
      </div>
      <button type="button" class="g-start" id="gStart">
        <span class="g-play">▶</span>
        <span>{T("OYNA", "PLAY")}</span>
        <small>{T("Basılı saxla: qaz · burax: tormoz · stansiyada dayan · qırmızı işıqdan keçmə", "Hold: go · release: brake · stop at stations · never run a red")}</small>
      </button>
      <div class="g-over" id="gOver">
        <b>{T("Qəza!", "Crash!")}</b>
        <div class="g-score"><span>{T("Qazanc", "Earned")}</span><strong data-score>0 ₼</strong><span>{T("Rekord", "Best")}: <em data-best>0 ₼</em></span></div>
        <div class="g-row">
          <button type="button" class="btn primary small" data-again>{T("Yenidən", "Again")} ↻</button>
          <a class="btn small" href="https://siloveu.itch.io/metro-tycoon" target="_blank" rel="noopener">{T("Tam oyunu oyna", "Play the full game")} ↗</a>
        </div>
      </div>
      <div class="g-toast" id="gToast" role="status" aria-live="polite"></div>
    </div>

    <div class="cta reveal-hero d4">
      <a class="btn primary magnet" href="#projects">{T("Layihələrə bax", "See the projects")}<span class="arr">→</span></a>
      {f'<a class="btn magnet" href="{CV_PDF}" target="_blank" rel="noopener">Download CV<span class="arr">↓</span></a>' if LANG == "en" else ""}
      <a class="btn magnet" href="#services">{T("Sayt sifariş et", "Order a website")}<span class="arr">→</span></a>
      {"" if LANG == "en" else f'<a class="btn magnet" href="https://siloveu.itch.io/metro-tycoon" target="_blank" rel="noopener"><span>🎮</span>{T("Metro Tycoon tam versiya", "Metro Tycoon full game")}</a>'}
    </div>
  </div>

  <div class="wrap">
    <div class="stats reveal">
      <div class="stat"><div class="n" data-count="{n}">{n}</div><div class="l">{T("canlı layihə", "live projects")}</div></div>
      <div class="stat"><div class="n" data-count="{counts['game']}">{counts['game']}</div><div class="l">{T("oyun", "game")}</div></div>
      <div class="stat"><div class="n" data-count="{counts['research']}">{counts['research']}</div><div class="l">{T("tədqiqat layihəsi", "research projects")}</div></div>
      <div class="stat"><div class="n" data-count="{counts['service'] + counts['web']}">{counts['service'] + counts['web']}</div><div class="l">{T("sayt, xidmət və alət", "sites, services &amp; tools")}</div></div>
    </div>
  </div>

  <div class="marquee" aria-hidden="true"><div class="tilt">
    <div class="mq"><span class="f">METRO TYCOON</span><span class="x">✦</span><span>PROVGUARD</span><span class="x">✦</span><span class="s">PHARMARIS</span><span class="x">✦</span><span>BATHSHOP.AZ</span><span class="x">✦</span><span>GRAPHGUARD</span><span class="x">✦</span><span class="f">MANSIA</span><span class="x">✦</span><span>AGENT AUDIT</span><span class="x">✦</span><span class="s">SAYTYOXLA</span><span class="x">✦</span><span class="f">METRO TYCOON</span><span class="x">✦</span><span>PROVGUARD</span><span class="x">✦</span><span class="s">PHARMARIS</span><span class="x">✦</span><span>BATHSHOP.AZ</span><span class="x">✦</span><span>GRAPHGUARD</span><span class="x">✦</span><span class="f">MANSIA</span><span class="x">✦</span><span>AGENT AUDIT</span><span class="x">✦</span><span class="s">SAYTYOXLA</span><span class="x">✦</span></div>
    <div class="mq rev"><span>KARUSEL TORNA</span><span class="x">●</span><span class="s">İNCİ JEWELLERY</span><span class="x">●</span><span>AI-NIDS LAB</span><span class="x">●</span><span>PROMPT INJECTION</span><span class="x">●</span><span class="f">AYFAR</span><span class="x">●</span><span>KARUSEL TORNA</span><span class="x">●</span><span class="s">İNCİ JEWELLERY</span><span class="x">●</span><span>AI-NIDS LAB</span><span class="x">●</span><span>PROMPT INJECTION</span><span class="x">●</span><span class="f">AYFAR</span><span class="x">●</span></div>
  </div></div>

  <section id="projects" class="hs" >
    <div class="hs-sticky" id="hs">
      <div class="hs-head wrap">
        <div>
          <div class="sec-num">01 — {T("İŞLƏR", "WORK")}</div>
          <h2>{T("Layihələr", "Projects")}</h2>
        </div>
        <div class="hs-meta">
          <div class="hs-count"><b data-cur>01</b><span>/ {n:02d}</span></div>
          <div class="hs-chips">{chips}</div>
        </div>
      </div>
      <div class="hs-track">{''.join(slides)}
      </div>
      <div class="hs-foot wrap"><div class="hs-bar"><i></i></div><span class="hs-hint">{T("Aşağı sürüşdür →", "Scroll down →")}</span></div>
    </div>
  </section>

{services_html()}
{reviews_html()}
{security_html()}
  <section id="about">
    <div class="wrap">
      <div class="sec-head reveal"><div><div class="sec-num">{sec_no(4)} — {T("MƏN", "ME")}</div><h2>{T("Haqqımda", "About me")}</h2></div></div>
      <div class="about">
        <div class="reveal">
          {T("Salam, mən <em>Ziya Əzizovam</em>. İnternetdə <em>ayfar</em> kimi tanınıram.", "Hi, I'm <em>Ziya Azizov</em>, known online as <em>ayfar</em>.", "p", "big")}
          {"<p>I live in Baku, Azerbaijan. I'm an engineer working in programming, cybersecurity and artificial intelligence.</p>" if LANG == "en" else ""}{"" if LANG == "en" else T("2005-ci ildə Bakı şəhərində anadan olmuşam və Bakıda yaşayıram. Proqramlaşdırma, kibertəhlükəsizlik və süni intellekt ilə məşğul olan mühəndisəm.", "I was born in Baku in 2005 and still live there. I'm an engineer working in programming, cybersecurity and artificial intelligence.", "p")}
          {T("Bakalavr təhsilimi Azərbaycan Dövlət Neft və Sənaye Universitetində (ADNSU) Mexatronika və Robototexnika ixtisası üzrə almışam. Hazırda Bakı Ali Neft Məktəbində (BHOS) texniki sistemlərdə idarəetmə üzrə magistr təhsili alıram.", "I earned my bachelor's degree in Mechatronics and Robotics at Azerbaijan State Oil and Industry University (ASOIU). I'm now studying for a master's degree in control in technical systems at Baku Higher Oil School (BHOS).", "p")}
          {T("Bu dünyanı mənə bakalavrın 1-ci kursunda keçdiyimiz <b>Fundamentals of Programming</b> fənni tanıtdı. 2023-cü ildə, hələ 2-ci kursda ikən proqramlaşdırma və kibertəhlükəsizliyə ciddi maraq saldım və işə öz kompüterimə <b>Kali Linux</b> əməliyyat sistemini quraşdırmaqla, özüm başladım.", "This world was opened to me by the <b>Fundamentals of Programming</b> course in my first year. In 2023, in my second year, I got seriously into programming and cybersecurity and started on my own by installing <b>Kali Linux</b> on my computer.", "p")}
          {T("Düşünürəm ki, kibertəhlükəsizlik və süni intellekt uzun illər boyu ən güclü sahələr olaraq qalacaq və bu sahələrdə bacarıqlı mühəndislərə həmişə ehtiyac olacaq. Bu sahələrdəki işimdən əlavə, şirkətlərin, professorların və insanların işini əhəmiyyətli dərəcədə yüngülləşdirə biləcək maraqlı layihələr də yaradıram. Onların hamısı bu saytdadır.", "I believe cybersecurity and AI will stay among the strongest fields for many years, and skilled engineers will always be needed there. Alongside that work, I build projects that can make life noticeably easier for companies, professors and everyday people. All of them are on this site.", "p")}
          {hire_html()}
          <ul class="sr">{"".join(f"<li>{s}</li>" for s in SKILLS)}</ul>
          <div class="skills" aria-hidden="true"><div class="mq"><span>Python</span><span>JavaScript</span><span>HTML5 · CSS</span><span>Canvas</span><span>PyTorch</span><span>FastAPI</span><span>Game dev</span><span>C++</span><span>Assembly</span><span>Linux</span><span>Docker</span><span>Vercel</span><span>Python</span><span>JavaScript</span><span>HTML5 · CSS</span><span>Canvas</span><span>PyTorch</span><span>FastAPI</span><span>Game dev</span><span>C++</span><span>Assembly</span><span>Linux</span><span>Docker</span><span>Vercel</span></div></div>
        </div>
        <div class="idcard reveal tiltable">
          <div class="photo"><button type="button" class="photo-zoom" data-zoom="/img/ziya-azizov-ayfar.webp?v={V}"><img src="/img/ziya-azizov-ayfar-s.webp?v={V}" srcset="/img/ziya-azizov-ayfar-s.webp?v={V} 360w, /img/ziya-azizov-ayfar.webp?v={V} 900w" sizes="(min-width: 900px) 440px, 92vw" width="900" height="900" alt="{X("Ziya Əzizov (ayfar), Bakıdan veb developer və kibertəhlükəsizlik mühəndisi", "Ziya Azizov (ayfar), web developer and cybersecurity engineer from Baku")}" loading="lazy" decoding="async"></button><span class="photo-badge"><i></i>{"Baku" if LANG == "en" else X("Bakı · 2005", "Baku · 2005")}</span></div>
          <h3>{T("Ziya Əzizov", "Ziya Azizov")}</h3>
          <div class="handle">@ayfar</div>
          <dl>
            <div><dt>{T("Nə edirəm", "What I make")}</dt>{T("Saytlar · Oyunlar · Alətlər · Tədqiqat", "Websites · Games · Tools · Research", "dd")}</div>
            <div><dt>{T("Təhsil", "Education")}</dt>{T("BHOS: Texniki sistemlərdə idarəetmə, magistratura (2026–)", "BHOS: M.S. Control in Technical Systems (2026–)", "dd")}{T("ADNSU: Mexatronika və Robototexnika, bakalavr (2022–2026)", "ASOIU: B.S. Mechatronics &amp; Robotics (2022–2026)", "dd")}</div>
            <div><dt>{T("Dillər", "Languages")}</dt>{T("Azərbaycan · İngilis (C1) · Türk", "Azerbaijani · English (C1) · Turkish", "dd")}</div>
            <div><dt>{T("Yer", "Location")}</dt>{"<dd>Baku, Azerbaijan</dd>" if LANG == "en" else T("Bakı, Azərbaycan · 2005", "Baku, Azerbaijan · born 2005", "dd")}</div>
            <div><dt>{T("Sahələr", "Fields")}</dt>{T("Proqramlaşdırma · Kibertəhlükəsizlik · Süni intellekt", "Programming · Cybersecurity · AI", "dd")}</div>
          </dl>
        </div>
      </div>
    </div>
  </section>

  <section id="faq">
    <div class="wrap">
      <div class="sec-head reveal"><div><div class="sec-num">{sec_no(5)} — {T("SUAL-CAVAB", "FAQ")}</div><h2>{T("Tez-tez soruşulanlar", "Questions")}</h2></div></div>
      <div class="faq">{faq_html()}
      </div>
    </div>
  </section>

  <section id="contact">
    <div class="wrap">
      <div class="contact reveal">
        <div class="sec-num">{sec_no(6)} — {T("ƏLAQƏ", "CONTACT")}</div>
        {T("Gəlin, danışaq.", "Let's talk.", "h2")}
        {T("Özünüzə sayt sifariş etmək istəyirsinizsə, ya da sayt, oyun və ya layihə haqqında sualınız varsa, WhatsApp-a yazın və ya zəng edin.", "Want a website of your own, or have a question about a site, game or project? Message me on WhatsApp or call.", "p")}
        <div class="row">
          <a class="btn primary magnet" href="{wa_order()}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>
          <a class="btn magnet" href="tel:{PHONE}">📞 <span>{PHONE_SHOW}</span></a>
          <button type="button" class="btn magnet" data-msg-open>✉ {T("Saytdan mesaj yaz", "Send a message")}</button>
          <a class="btn magnet" href="mailto:{EMAIL}">✉ <span>E-mail</span></a>
          <a class="btn magnet" href="https://www.linkedin.com/in/ziyaazizov" target="_blank" rel="noopener">LinkedIn <span class="arr">→</span></a>
          <a class="btn magnet" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram <span class="arr">→</span></a>
          <a class="btn magnet" href="{FACEBOOK}" target="_blank" rel="noopener">Facebook <span class="arr">→</span></a>
          <a class="btn magnet" href="{YOUTUBE}" target="_blank" rel="noopener">YouTube <span class="arr">→</span></a>
          <a class="btn magnet" href="{X_URL}" target="_blank" rel="noopener">X <span class="arr">→</span></a>
          <a class="btn magnet" href="https://github.com/ziko-asm" target="_blank" rel="noopener">GitHub <span class="arr">→</span></a>
          {f'<a class="btn magnet" href="{CV_PDF}" target="_blank" rel="noopener">CV (PDF) <span class="arr">↓</span></a>' if LANG == "en" else ""}
        </div>
      </div>
    </div>
  </section>
</main>
"""
    page += footer()
    page += '\n</body>\n</html>\n'
    if LANG == "en":
        page = game_to_end(page)
    with open(out_path("index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)


def out_path(*parts):
    """File path for the current language (az at the root, others in en/ and ru/), creating folders."""
    d = os.path.join(ROOT, *([] if LANG == "az" else [LANG]), *parts[:-1])
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, parts[-1])


def project_ld(p, desc, path):
    """Structured data for a project page: what the project is, who made it, and where it sits on the site."""
    import json
    url = CANON + LP() + path
    kind = {"game": "VideoGame", "web": "WebSite", "research": "SoftwareSourceCode"}.get(p["cat"], "WebApplication")
    if p["slug"] == "agent-audit":
        kind = "Service"
    work = {"@context": "https://schema.org", "@type": kind, "name": X(*p["name"]), "description": desc,
            "url": url, "image": SITE + f"/img/og/{p['slug']}.jpg", "inLanguage": LANG,
            ("provider" if kind == "Service" else "author"): {"@id": CANON + "/#ziya"}, "sameAs": p["url"]}
    if p.get("github"):
        work["codeRepository"] = p["github"]
    if kind == "VideoGame":
        work["gamePlatform"] = "Web browser"
    if kind == "WebApplication":
        work["applicationCategory"] = "SecurityApplication"
        work["operatingSystem"] = "Any"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "ayfar", "item": CANON + LP() + "/"},
        {"@type": "ListItem", "position": 2, "name": X("Layihələr", "Projects"), "item": CANON + LP() + "/#projects"},
        {"@type": "ListItem", "position": 3, "name": X(*p["name"]), "item": url}]}
    return "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>\n' for d in (work, crumbs))


def build_project(i, p):
    nxt = P[(i + 1) % len(P)]
    prv = P[(i - 1) % len(P)]
    name_az, name_en = p["name"]
    desc = X(*p["summary"])
    path = f"/p/{p['slug']}.html"
    page = head(f"{X(name_az, name_en)} — {X(*p['tag'])} | ayfar", desc, path, f"img/og/{p['slug']}.jpg")
    page += project_ld(p, desc, path)
    page += css("project.css") + f'</head>\n<body class="proj pc-{p["slug"]}">\n'
    page += chrome_bits(path)
    body = "".join(f"<p>{X(a, e)}</p>" for a, e in zip(*p["body"]))
    bullets = "".join(f"<li>{X(a, e)}</li>" for a, e in zip(*p["bullets"]))
    note = f'{T(p["note"][0], p["note"][1], "div", "note")}' if p["note"] else ""
    gh = f'<a class="btn magnet" href="{p["github"]}" target="_blank" rel="noopener">GitHub <span class="arr">→</span></a>' if p["github"] else ""
    chips = "".join(L(c, "span", "chip") for c in p["chips"])
    st = T("canlı", "live") if p["status"] == "on" else T("müvəqqəti dayanıb", "offline for now")
    page += f"""
<main id="main">
  <section class="p-hero wrap">
    <a class="back" href="{LP()}/#projects" data-nav>← {T("Bütün layihələr", "All projects")}</a>
    <div class="p-tags reveal-hero"><span class="tag {p['cat']}">{T(*p['tag'])}</span><span class="tag {p['status']}">{st}</span><span class="p-num">{i + 1:02d} / {len(P):02d}</span></div>
    <h1 class="reveal-hero d1">{T(name_az, name_en)}</h1>
    {T(p['summary'][0], p['summary'][1], 'p', 'p-lead reveal-hero d2')}
    <div class="p-cta reveal-hero d3">
      <a class="btn primary magnet" href="{p['url']}" target="_blank" rel="noopener">{T(*p['go'])} <span class="arr">↗</span></a>
      {gh}
      {"".join(f'<a class="btn magnet" href="{LP()}/articles/{a["slug"]}.html" data-nav>📝 {T("Məqaləni oxu", "Read the write-up")} <span class="arr">→</span></a>' for a in ARTICLES if a["project"] == p["slug"])}
    </div>
    <a class="p-media reveal-hero d4 tiltable" data-tilt="4" href="{p['url']}" target="_blank" rel="noopener" aria-label="{E(X(*p['name']))}: {E(p['show'])}">{media_fixed(p, badges=False, sizes=HERO_SIZES, hero=True)}</a>
  </section>

  <section class="wrap p-grid">
    <div class="p-text reveal">
      <h2 class="sec-num">{T("NƏ EDİR", "WHAT IT DOES")}</h2>
      <div>{body}</div>
      {note}
    </div>
    <div class="p-side reveal">
      <div class="metric big"><div class="v">{L(p['metric'][0])}</div>{T(p['metric'][1], p['metric'][2], 'div', 'd')}</div>
      <div class="p-box">
        <h2 class="sec-num">{T("ƏSAS XÜSUSİYYƏTLƏR", "HIGHLIGHTS")}</h2>
        <ul>{bullets}</ul>
      </div>
      <div class="p-box">
        <h2 class="sec-num">{T("TEXNOLOGİYALAR", "BUILT WITH")}</h2>
        <div class="chips">{chips}</div>
        <div class="p-url"><span>URL</span><a href="{p['url']}" target="_blank" rel="noopener">{E(p['show'])} ↗</a></div>
      </div>
    </div>
  </section>

  <section class="wrap p-next">
    <a class="prev" href="{prv['slug']}.html" data-nav><small>← {T("Əvvəlki", "Previous")}</small><b>{T(*prv['name'])}</b></a>
    <a class="next pc-{nxt['slug']}" href="{nxt['slug']}.html" data-nav><small>{T("Növbəti layihə", "Next project")} →</small><b>{T(*nxt['name'])}</b></a>
  </section>
</main>
"""
    page += footer()
    page += '\n</body>\n</html>\n'
    with open(out_path("p", f"{p['slug']}.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)


ARTICLES = [dict(
    slug="provguard",
    title="Stop asking \"is this text malicious?\" — how I stopped 144/144 prompt-injection attacks on an AI banking agent",
    desc="Why prompt-injection detectors break on new data, and how ProvGuard blocks hijacked tool calls by checking where each argument came from: 144/144 AgentDojo banking attacks stopped, 33% → 0% on a live agent.",
    seo_title="ProvGuard: how I stopped 144/144 prompt-injection attacks",
    date="2026-11-01", project="provguard", body="content/provguard-article.html", og="img/og/provguard.jpg",
)]


def build_articles():
    import json
    for a in ARTICLES:
        with open(os.path.join(ROOT, a["body"]), encoding="utf-8") as f:
            body = f.read()
        # wide code blocks and tables scroll sideways on phones; make them reachable from the keyboard
        body = body.replace("<pre>", '<pre tabindex="0">').replace("<table>", '<table tabindex="0">')
        path = f"/articles/{a['slug']}.html"
        url = CANON + path  # the text is English everywhere, so every language version points here
        proj = next(p for p in P if p["slug"] == a["project"])
        page = head(a["seo_title"] + " — ayfar", a["desc"], path, a["og"], alternates=False, canonical=url)
        page = page.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
        # the article itself is written in English on every language's copy
        page = page.replace(f'<meta property="og:locale" content="{LOCALE[LANG]}">', '<meta property="og:locale" content="en_US">')
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
              "datePublished": a["date"], "inLanguage": "en", "url": url, "image": SITE + "/" + a["og"],
              "author": {"@type": "Person", "@id": CANON + "/#ziya", "name": "Ziya Azizov", "url": CANON + "/"},
              "publisher": {"@id": CANON + "/#ayfar"}}
        page += css("project.css") + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n<body class="proj article pc-article">\n'
        page += chrome_bits(path)
        note = {"az": "Bu məqalə ingilis dilindədir.", "ru": "Статья на английском языке."}.get(LANG)
        note = f'<p class="art-note">{note}</p>' if note else ""
        page += f"""
<main id="main">
  <article class="wrap art">
    <a class="back" href="{LP()}/p/{a['project']}.html" data-nav>← {X(*proj['name'])}</a>
    <div class="p-tags"><span class="tag research">{T("Məqalə", "Article")}</span><span class="p-num">{a['date']} · Ziya Azizov</span></div>
    <h1 lang="en">{E(a['title'])}</h1>
    {note}
    <div class="art-body" lang="en">{body}</div>
  </article>
</main>
"""
        page += footer()
        page += '\n</body>\n</html>\n'
        with open(out_path("articles", a["slug"] + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(page)


def build_404():
    page = head("Səhifə tapılmadı · Page not found · Страница не найдена — ayfar",
                "Bu səhifə mövcud deyil. This page does not exist. Такой страницы нет.", "/", "img/og/home.jpg",
                alternates=False, canonical="", noindex=True)
    page += '</head>\n<body>\n' + chrome_bits("/")
    page += f"""
<main id="main">
  <section class="nf wrap">
    <div class="nf-code" aria-hidden="true">404</div>
    {T("Bu stansiya hələ açılmayıb", "This station isn't open yet", "h1")}
    {T("Axtardığınız səhifə yoxdur və ya yeri dəyişib. Ana səhifəyə qayıdın və ya birbaşa yazın.", "The page you're looking for doesn't exist or has moved. Go back home or message me directly.", "p")}
    <div class="nf-go">
      <a class="btn primary magnet" href="/">{T("Ana səhifə", "Home")} <span class="arr">→</span></a>
      <a class="btn magnet" href="/#projects">{T("Layihələr", "Projects")} <span class="arr">→</span></a>
      <a class="btn magnet" href="{wa_order()}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>
    </div>
    <div class="nf-langs">
      <p lang="en">This page doesn't exist or has moved. <a href="/en/">Go to the English home page\u00a0→</a></p>
      <p lang="ru">Такой страницы нет или она переехала. <a href="/ru/">Перейти на главную на русском\u00a0→</a></p>
    </div>
  </section>
</main>
"""
    page += footer()
    page += '\n</body>\n</html>\n'
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)


def build_js():
    """assets/src/*.js -> assets/*.js without comments and whitespace (pip install rjsmin==1.2.4).
    The explanations stay in the source; the browser gets the short version."""
    import glob
    import rjsmin
    for src in glob.glob(os.path.join(ROOT, "assets", "src", "*.js")):
        with open(src, encoding="utf-8") as f:
            out = rjsmin.jsmin(f.read(), keep_bang_comments=False)
        with open(os.path.join(ROOT, "assets", os.path.basename(src)), "w", encoding="utf-8", newline="\n") as f:
            f.write(out + "\n")


def build_vercel_json():
    """Security headers for Vercel. The CSP allows the inline <script> and the inline <style> blocks by
    their hashes, recomputed on every build, so neither scripts nor styles need 'unsafe-inline'."""
    import base64
    import glob
    import hashlib
    import json
    import re
    def sha(text):
        return "'sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode() + "'"
    hashes, style_hashes = set(), set()
    built = [f for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
             if not os.path.relpath(f, ROOT).replace(os.sep, "/").startswith(("tests/", "content/", "node_modules/"))]
    for f in built:
        with open(f, encoding="utf-8") as fh:
            html = fh.read()
        hashes |= {sha(m) for m in re.findall(r"<script>(.*?)</script>", html, re.S)}
        style_hashes |= {sha(m) for m in re.findall(r"<style>(.*?)</style>", html, re.S)}
    csp = ("default-src 'self'; "
           f"script-src 'self' {' '.join(sorted(hashes))}; "
           f"style-src 'self' {' '.join(sorted(style_hashes))}; "
           "font-src 'self'; "
           "img-src 'self' data:; connect-src 'self' " + SCAN_SITE + " https://formspree.io; "
           "frame-ancestors 'self'; base-uri 'self'; form-action 'self' https://formspree.io; object-src 'none'; upgrade-insecure-requests")
    headers = [
        ("X-Frame-Options", "SAMEORIGIN"),
        ("X-Content-Type-Options", "nosniff"),
        ("Referrer-Policy", "strict-origin-when-cross-origin"),
        ("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=()"),
        ("Strict-Transport-Security", "max-age=63072000; includeSubDomains"),
        ("Content-Security-Policy", csp),
        # every resource is the site's own, so the page can be cross-origin isolated
        ("Cross-Origin-Opener-Policy", "same-origin"),
        ("Cross-Origin-Embedder-Policy", "require-corp"),
        ("Cross-Origin-Resource-Policy", "same-origin"),
        # Vercel answers static files with "Access-Control-Allow-Origin: *"; nothing here is meant for other sites
        ("Access-Control-Allow-Origin", CANON),
    ]
    cache = [
        # fonts carry a content hash and CSS/JS/images are versioned with ?v=, so they can be cached for a year
        ("/fonts/(.*)", "public, max-age=31536000, immutable"),
        ("/assets/(.*)", "public, max-age=31536000, immutable"),
        ("/img/(.*)", "public, max-age=31536000, immutable"),  # page images carry ?v=; bump V when replacing one
    ]
    cfg = {
        # the articles used to live under /yazilar/: old links (LinkedIn, CVs, Google) keep working
        "redirects": [{"source": "/:lang(en|ru)/yazilar/:slug([^./]+)", "destination": "/:lang/articles/:slug.html", "permanent": True},
                      {"source": "/yazilar/:slug([^./]+)", "destination": "/articles/:slug.html", "permanent": True},
                      {"source": "/:lang(en|ru)/yazilar/:slug", "destination": "/:lang/articles/:slug", "permanent": True},
                      {"source": "/yazilar/:slug", "destination": "/articles/:slug", "permanent": True},
                      # a page address typed or shared without ".html" used to be a 404
                      {"source": "/:lang(en|ru)/:dir(p|articles)/:slug([^./]+)", "destination": "/:lang/:dir/:slug.html", "permanent": True},
                      {"source": "/:dir(p|articles)/:slug([^./]+)", "destination": "/:dir/:slug.html", "permanent": True},
                      # one address per page
                      {"source": "/index.html", "destination": "/", "permanent": True},
                      {"source": "/:lang(en|ru)/index.html", "destination": "/:lang/", "permanent": True},
                      {"source": "/:lang(en|ru)", "destination": "/:lang/", "permanent": True}],
        "headers": [{"source": "/(.*)", "headers": [{"key": k, "value": v} for k, v in headers]}]
        + [{"source": src, "headers": [{"key": "Cache-Control", "value": val}]} for src, val in cache]}
    with open(os.path.join(ROOT, "vercel.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(cfg, indent=2) + "\n")


if __name__ == "__main__":
    build_js()
    for LANG in LANGS:
        build_index()
        for i, p in enumerate(P):
            build_project(i, p)
        build_articles()
    LANG = "az"
    build_404()
    build_seo_files()
    build_vercel_json()
    if MISSING:
        import sys
        miss = sorted(set(MISSING))
        with open(os.path.join(ROOT, "ru_missing.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(miss))
        sys.exit(f"{len(miss)} strings have no Russian translation in ru.py (listed in ru_missing.txt)")
    print(f"built {len(LANGS)} languages: index, {len(P)} project pages and {len(ARTICLES)} article(s) each")
