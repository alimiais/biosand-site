"""Bilingual page copy. Edit wording here. Edit placeholders in src/config.py.

Keep each page's ar and en blocks aligned. Do not add financial figures, client or
partner names, leader names, a commercial-registration number, or a claim that a
manufacturing site already exists.
"""

NAV = [
    ("home", {"ar": "الرئيسية", "en": "Home"}),
    ("about", {"ar": "من نحن", "en": "About"}),
    ("divisions", {"ar": "أقسامنا", "en": "Divisions"}),
    ("commitments", {"ar": "التزاماتنا", "en": "Commitments"}),
    ("contact", {"ar": "تواصلوا معنا", "en": "Contact"}),
]

DIVISION_NAV = [
    ("divisions", {"ar": "نظرة عامة", "en": "Overview"}),
    ("gensand", {"ar": "GenSAND", "en": "GenSAND"}),
    ("aisand", {"ar": "AiSAND", "en": "AiSAND"}),
    ("prosand", {"ar": "ProSAND", "en": "ProSAND"}),
]

FOOTER_DIVISIONS = [
    ("gensand", {"ar": "GenSAND · الجينوميات", "en": "GenSAND · Genomics"}),
    ("aisand", {"ar": "AiSAND · الذكاء الاصطناعي", "en": "AiSAND · Medical AI"}),
    ("prosand", {"ar": "ProSAND · البروتينات", "en": "ProSAND · Proteins"}),
]

UI = {
    "ar": {
        "skip": "تخطَّ إلى المحتوى",
        "menu_open": "القائمة",
        "menu_close": "إغلاق القائمة",
        "lang_label": "English",
        "lang_code": "en",
        "explore": "تصفح",
        "divisions": "الأقسام",
        "legal": "النظام",
        "privacy": "الخصوصية",
        "terms": "الشروط",
        "blurb": "شركة سعودية للتقنية الحيوية والذكاء الاصطناعي الطبي، مقرّها الرياض. البيانات التي نتعامل معها تبقى داخل المملكة.",
        "prelim": "نسخة مبدئية من الموقع. البريد والعنوان الوطني ورقم السجل التجاري تُستكمل عند اعتمادها.",
        "rights": "© 2026 BIO SAND LLC",
        "city": "الرياض، المملكة العربية السعودية",
        "email_label": "البريد",
        "address_label": "العنوان الوطني",
        "cr_label": "السجل التجاري",
        "crumbs": "مسار الصفحة",
        "required": "مطلوب",
        "send": "إرسال",
        "name": "الاسم",
        "org": "الجهة",
        "kind": "نوع الطلب",
        "message": "الرسالة",
        "choose": "اختاروا",
        "kinds": [
            ("research", "تعاون بحثي"),
            ("supply", "توريد"),
            ("general", "استفسار عام"),
        ],
        "field_error": "يرجى تعبئة هذا الحقل.",
        "form_note": "النموذج غير مربوط بصندوق بريد بعد. لن تُرسل الرسالة حتى يُعتمد عنوان الاستقبال، ويُستبدل عندها %%EMAIL%%.",
        "pending": "لم تُرسل الرسالة. هذه نسخة مبدئية، وبريد الاستقبال لم يُعتمد بعد. عند اعتماده يُستبدل %%EMAIL%% في هذه الصفحة بعنوان الشركة.",
        "mailto": "إن كان بريد جهازكم مهيأً فستُفتح رسالة جاهزة. إن لم تُفتح، استخدموا العنوان الظاهر في الصفحة.",
        "missing_title": "الصفحة غير موجودة",
        "missing_text": "هذا العنوان لا يطابق صفحة في موقع BioSAND.",
        "missing_home": "الصفحة الرئيسية",
        "missing_en": "English home",
        "fig_fallback": "صورة تعبيرية",
    },
    "en": {
        "skip": "Skip to content",
        "menu_open": "Menu",
        "menu_close": "Close menu",
        "lang_label": "العربية",
        "lang_code": "ar",
        "explore": "Explore",
        "divisions": "Divisions",
        "legal": "Legal",
        "privacy": "Privacy",
        "terms": "Terms",
        "blurb": "A Saudi biotechnology and medical-AI company based in Riyadh. The data we handle stays in the Kingdom.",
        "prelim": "A preliminary version of the site. The mailbox, national address, and commercial-registration number will be added once confirmed.",
        "rights": "© 2026 BIO SAND LLC",
        "city": "Riyadh, Saudi Arabia",
        "email_label": "Email",
        "address_label": "National address",
        "cr_label": "Commercial registration",
        "crumbs": "Breadcrumb",
        "required": "Required",
        "send": "Send",
        "name": "Name",
        "org": "Organisation",
        "kind": "Request type",
        "message": "Message",
        "choose": "Choose",
        "kinds": [
            ("research", "Research collaboration"),
            ("supply", "Supply"),
            ("general", "General enquiry"),
        ],
        "field_error": "Please fill in this field.",
        "form_note": "This form is not connected to a mailbox yet. Nothing is sent until the receiving address is confirmed and %%EMAIL%% is replaced.",
        "pending": "Your message was not sent. This is a preliminary version, and the mailbox has not been confirmed. When it is, %%EMAIL%% on this page will be replaced with the company address.",
        "mailto": "If mail is set up on this device, a draft should open. If it does not, use the address shown on this page.",
        "missing_title": "Page not found",
        "missing_text": "This address does not match a page on the BioSAND site.",
        "missing_home": "Arabic home",
        "missing_en": "English home",
        "fig_fallback": "Illustrative image",
    },
}

IMAGES = {
    "helix": {"w": 1280, "h": 720, "portrait": False},
    "hq": {"w": 1600, "h": 900, "portrait": False},
    "lab": {"w": 1600, "h": 900, "portrait": False},
    "riyadh": {"w": 1280, "h": 720, "portrait": False},
    "office": {"w": 864, "h": 1152, "portrait": True},
    "team": {"w": 1280, "h": 720, "portrait": False},
    "imaging": {"w": 1600, "h": 900, "portrait": False},
    "proteins": {"w": 1600, "h": 900, "portrait": False},
    "og": {"w": 1200, "h": 630, "portrait": False},
}

PAGES = [
    {
        "id": "home",
        "path": "",
        "crumb": {"ar": "الرئيسية", "en": "Home"},
        "ar": {
            "title": "BioSAND | معرفة حيوية من الرياض",
            "description": "BioSAND شركة سعودية في الرياض تجمع الجينوميات والتشخيص الدقيق، والذكاء الاصطناعي الطبي، والبروتينات والتصنيع الحيوي. تبقى البيانات داخل المملكة.",
            "blocks": [
                {
                    "type": "hero",
                    "kicker": "الرياض · المملكة العربية السعودية",
                    "title": "معرفةٌ حيوية تُنتَج في المملكة",
                    "lede": "شركةٌ سعودية واحدة تجمع البيانات والعلم والتصنيع، لتُطوَّر حلول التشخيص والوقاية والعلاج هنا، وتبقى بياناتها هنا.",
                    "primary": ("divisions", "تعرّفوا إلى الأقسام"),
                    "secondary": ("contact", "تواصلوا معنا"),
                    "image": "hq",
                    "alt": "تصور معماري لمبنى BioSAND عند الغسق، بواجهة مثقبة وممر مائي",
                    "caption": "تصور معماري. ليس مقراً قائماً للشركة ولا منشأة عاملة.",
                    "concept": "تصور معماري",
                    "chips": ["GenSAND", "AiSAND", "ProSAND", "تبقى البيانات داخل المملكة"],
                },
                {
                    "type": "prose",
                    "title": "شركة واحدة، وسلسلة واحدة",
                    "paragraphs": [
                        "BioSAND، واسمها القانوني BIO SAND LLC، شركة سعودية للتقنية الحيوية والذكاء الاصطناعي الطبي، مقرّها الرياض. تعمل من خلال ثلاثة أقسام مترابطة: الجينوميات والتشخيص الدقيق، والذكاء الاصطناعي الطبي، والبروتينات والتصنيع الحيوي.",
                        "غايتنا أن تتحوّل البيانات والعلم إلى أدوات تشخيص، وإلى دعم أوضح للقرار السريري، وإلى مواد نخطط لتصنيعها داخل المملكة لخدمة الرعاية الصحية. صدر السجل التجاري في 25 أغسطس 2026، وهو تاريخ الانطلاقة الرسمية. رقم السجل والعنوان الوطني يُضافان عند اعتمادهما.",
                    ],
                },
                {
                    "type": "cards",
                    "tone": "mist",
                    "title": "ثلاثة أقسام، وسلسلة واحدة",
                    "intro": "الجينوميات تُنتج البيانات، والذكاء الاصطناعي يحوّلها إلى دعم للقرار السريري، والبروتينات توفّر المواد التي يُراد أن تبدأ بها السلسلة داخل المملكة.",
                    "items": [
                        {
                            "href": "gensand",
                            "index": "01",
                            "title": "GenSAND",
                            "image": "lab",
                            "alt": "تصور لمختبر جينوميات بصف من أجهزة التحليل. ليس مختبراً قائماً للشركة.",
                            "kicker": "الجينوميات والتشخيص الدقيق",
                            "text": "من خدمات المعلوماتية الحيوية وإعادة التحليل، إلى مختبر داخل المملكة على مراحل بعد ترخيص وزارة الصحة، وتقنية تفسير على المدى البعيد. البيانات الجينية التي نتعامل معها تبقى داخل المملكة.",
                            "more": "قسم الجينوميات",
                        },
                        {
                            "href": "aisand",
                            "index": "02",
                            "title": "AiSAND",
                            "image": "imaging",
                            "alt": "تصور لشاشة عمل تعرض رسماً رمزياً للصدر. ليست واجهة المنتج ولا حالة مريض.",
                            "kicker": "الذكاء الاصطناعي الطبي",
                            "text": "منصة تساعد الطبيب ولا تحلّ محلّه. القرار يبقى له. لا نعلن عن قدرة قبل التحقق منها، ولا نوسّع نطاقها قبل اعتمادها، ولا نعرض وحدة بعينها خدمة سريرية متاحة اليوم.",
                            "more": "منصة AiSAND",
                        },
                        {
                            "href": "prosand",
                            "index": "03",
                            "title": "ProSAND",
                            "image": "proteins",
                            "alt": "تصور لقاعة خزانات حيوية. اتجاه نخطط له، وليست منشأة قائمة.",
                            "kicker": "البروتينات والتصنيع الحيوي",
                            "text": "في مرحلة التأسيس. نخطط لإنتاج إنزيمات وبروتينات للاستخدام البحثي داخل المملكة، بدل الاعتماد على واردات تطول مددها وتضعف سلسلة تبريدها. لا خط إنتاج قبل ثبوت الطلب.",
                            "more": "قسم البروتينات",
                        },
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "title": "لماذا هذا العمل الآن",
                    "intro": "يقف كل قسم إلى جانب توجّه وطني قائم. نذكر التوافق لأنه يفسّر اتجاه العمل، وهو ليس دعماً حكومياً ولا اعتماداً ولا تكليفاً.",
                    "items": [
                        {
                            "title": "الجينوميات والاستراتيجية الوطنية للتقنية الحيوية",
                            "text": "قدرة على قراءة المعلومات الجينية وتفسيرها داخل المملكة، بحيث يعكس التشخيص والرعاية خصائص المجتمع الذي يخدمه.",
                        },
                        {
                            "title": "الذكاء الاصطناعي واستراتيجية البيانات والذكاء الاصطناعي",
                            "text": "توظيف البيانات والذكاء الاصطناعي في خدمة الأولويات الصحية. عام 2026 هو عام الذكاء الاصطناعي في المملكة، والمنصة تُبنى لتُعين الطبيب لا لتستبدله.",
                        },
                        {
                            "title": "التصنيع الحيوي وتوطين المواد",
                            "text": "إنتاج مواد حيوية حرجة داخل المملكة بدل استيرادها. ما نخطط له يبدأ بإنزيمات وبروتينات بحثية، ولا يتسع إلا بعد ثبوت الطلب.",
                        },
                    ],
                },
                {
                    "type": "band",
                    "kicker": "سيادة البيانات",
                    "title": "تبقى البيانات داخل المملكة",
                    "paragraphs": [
                        "نتعامل مع البيانات الشخصية والصحية وفق نظام حماية البيانات الشخصية. لا تُعامل البيانات الجينية كأصل يُتصرَّف فيه بلا قيد. الموافقة على فحص أو خدمة تقتصر على غرضها، وليست إذناً بإعادة الاستخدام في البحث أو تدريب النماذج أو الترخيص.",
                    ],
                    "href": "commitments",
                    "cta": "اقرأوا الالتزامات",
                },
                {
                    "type": "band",
                    "tone": "mist",
                    "title": "للحوار والتعاون البحثي",
                    "paragraphs": [
                        "إن كنتم جهة بحثية أو سريرية، أو مختبراً يبحث عن مسار توريد لاحق، فباب الحوار مفتوح. بريد الاستقبال في هذه النسخة ما زال بانتظار الاعتماد.",
                    ],
                    "href": "contact",
                    "cta": "صفحة التواصل",
                    "button": "soul",
                },
            ],
        },
        "en": {
            "title": "BioSAND | Biological knowledge from Riyadh",
            "description": "BioSAND is a Saudi biotechnology and medical-AI company in Riyadh. Genomics, medical AI, and biomanufacturing, in one chain. Data stays in the Kingdom.",
            "blocks": [
                {
                    "type": "hero",
                    "kicker": "Riyadh · Saudi Arabia",
                    "title": "Biological knowledge, produced in the Kingdom",
                    "lede": "One Saudi company brings data, science, and manufacturing together, so diagnostic, preventive, and therapeutic solutions are developed here, and the data stays here.",
                    "primary": ("divisions", "Explore the divisions"),
                    "secondary": ("contact", "Contact us"),
                    "image": "hq",
                    "alt": "An architectural concept of a BioSAND building at dusk, with a perforated facade and a water court",
                    "caption": "Architectural concept. Not an existing headquarters and not an operating facility.",
                    "concept": "Architectural Concept",
                    "chips": ["GenSAND", "AiSAND", "ProSAND", "Data stays in the Kingdom"],
                },
                {
                    "type": "prose",
                    "title": "One company, one chain",
                    "paragraphs": [
                        "BioSAND, legally BIO SAND LLC, is a Saudi biotechnology and medical-AI company based in Riyadh. It works through three connected divisions: genomics and precision diagnostics, medical AI, and proteins and biomanufacturing.",
                        "The aim is to turn data and science into diagnostic tools, clearer support for the clinical decision, and materials we plan to manufacture in the Kingdom for healthcare. The commercial registration was issued on 25 August 2026, the company’s formal start. The registration number and the national address will be added once confirmed.",
                    ],
                },
                {
                    "type": "cards",
                    "tone": "mist",
                    "title": "Three divisions, one chain",
                    "intro": "Genomics produces the data, artificial intelligence turns it into support for the clinical decision, and proteins supply the materials the chain is meant to start from, inside the Kingdom.",
                    "items": [
                        {
                            "href": "gensand",
                            "index": "01",
                            "title": "GenSAND",
                            "image": "lab",
                            "alt": "A concept of a genomics laboratory with a row of analysers. Not an operating company laboratory.",
                            "kicker": "Genomics and precision diagnostics",
                            "text": "From bioinformatics and reanalysis, to a laboratory inside the Kingdom in stages after a Ministry of Health licence, and interpretation technology over the longer term. Genomic data we handle stays in the Kingdom.",
                            "more": "Genomics division",
                        },
                        {
                            "href": "aisand",
                            "index": "02",
                            "title": "AiSAND",
                            "image": "imaging",
                            "alt": "A concept workstation screen with a symbolic chest image. Not the product interface, and not a patient case.",
                            "kicker": "Medical AI",
                            "text": "A platform that helps the physician and does not take their place. The decision stays with them. We do not announce a capability before it is validated, widen it before it is authorised, or present any module as a clinical service available today.",
                            "more": "AiSAND platform",
                        },
                        {
                            "href": "prosand",
                            "index": "03",
                            "title": "ProSAND",
                            "image": "proteins",
                            "alt": "A concept of a bioreactor hall. A direction we plan, not an operating facility.",
                            "kicker": "Proteins and biomanufacturing",
                            "text": "At the foundation stage. We plan to produce research-use enzymes and proteins in the Kingdom, instead of relying on imports with long lead times and a fragile cold chain. No production line before demand is shown.",
                            "more": "Proteins division",
                        },
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "title": "Why this work, now",
                    "intro": "Each division sits beside a national direction that already exists. We state the alignment because it explains the work. It is not government funding, endorsement, or a mandate.",
                    "items": [
                        {
                            "title": "Genomics and the National Biotechnology Strategy",
                            "text": "A capability, inside the Kingdom, to read and interpret genetic information so diagnosis and care reflect the society they serve.",
                        },
                        {
                            "title": "AI and the national strategy for data and artificial intelligence",
                            "text": "Putting data and AI to work for health priorities. 2026 is the Year of Artificial Intelligence in the Kingdom. The platform is being built to assist the physician, not to replace them.",
                        },
                        {
                            "title": "Biomanufacturing and local materials",
                            "text": "Producing critical biological materials in the Kingdom rather than importing them. What we plan begins with research enzymes and proteins, and widens only after demand is shown.",
                        },
                    ],
                },
                {
                    "type": "band",
                    "kicker": "Data sovereignty",
                    "title": "Data stays in the Kingdom",
                    "paragraphs": [
                        "Personal and health data are handled under the Personal Data Protection Law. Genomic data is not treated as an asset to be used without limit. Consent for a test or a service covers that purpose alone. It is not permission to reuse the data for research, model training, or licensing.",
                    ],
                    "href": "commitments",
                    "cta": "Read our commitments",
                },
                {
                    "type": "band",
                    "tone": "mist",
                    "title": "Research conversation, and a direct one",
                    "paragraphs": [
                        "If you are a research or clinical organisation, or a laboratory looking ahead to a future supply path, the conversation is open. The mailbox on this version is still waiting to be confirmed.",
                    ],
                    "href": "contact",
                    "cta": "Contact page",
                    "button": "soul",
                },
            ],
        },
    },
    {
        "id": "about",
        "path": "about/",
        "crumb": {"ar": "من نحن", "en": "About"},
        "ar": {
            "title": "من نحن | BioSAND",
            "description": "تعريف BioSAND ورؤيتها ورسالتها ومبادئ العمل. شركة سعودية في الرياض، سُجّلت تجارياً في 25 أغسطس 2026.",
            "kicker": "الرياض",
            "heading": "من نحن",
            "lede": "شركة سعودية تجمع البيانات والعلم والتصنيع في سلسلة واحدة، وتقدّم الدليل على الطموح.",
            "flagship_image": "hq",
            "flagship_alt": "تصور معماري لمبنى BioSAND عند الغسق، بواجهة مثقبة وممر مائي",
            "flagship_caption": "تصور معماري. ليس مقراً قائماً للشركة ولا منشأة عاملة.",
            "flagship_concept": "تصور معماري",
            "blocks": [
                {
                    "type": "prose",
                    "paragraphs": [
                        "BioSAND شركة سعودية للتقنية الحيوية والذكاء الاصطناعي الطبي، مقرّها الرياض. من خلال GenSAND وAiSAND وProSAND نعمل على أن تصبح البيانات الصحية وعلوم الحياة حلولاً تُطوَّر في المملكة، لا معرفةً تُستهلك من خارجها.",
                    ],
                },
                {
                    "type": "quotes",
                    "tone": "mist",
                    "title": "الرؤية والرسالة",
                    "intro": "تسترشد المسيرة برؤية السعودية 2030 وبالاستراتيجية الوطنية للتقنية الحيوية. هذا استرشاد وتوافق، لا ادّعاء دعم أو تكليف.",
                    "items": [
                        {"label": "رؤيتنا", "text": "مملكةٌ تُنتج المعرفة الحيوية بدلًا من أن تستهلكها."},
                        {"label": "رسالتنا", "text": "تحويل البيانات الصحية وعلوم الحياة إلى حلول تشخيصية ووقائية وعلاجية تُطوَّر وتُصنع في المملكة العربية السعودية."},
                    ],
                },
                {
                    "type": "split",
                    "image": "riyadh",
                    "alt": "أفق الرياض وبرج المملكة من نافذة مختبر عند الغروب",
                    "caption": "صورة تعبيرية لأفق الرياض من نافذة مختبر. ليست مقراً للشركة.",
                    "title": "الانطلاقة",
                    "paragraphs": [
                        "تأسست الشركة في الرياض، وصدر السجل التجاري لـ BIO SAND LLC في 25 أغسطس 2026. ذلك هو تاريخ بدئها الرسمي.",
                        "وُجدت BioSAND لتجمع علم الجينوم والذكاء الاصطناعي الطبي والتصنيع الحيوي، فتستطيع المملكة أن تشخّص أبكر، وأن تقرر على أدلة أمتن، وأن تصنع مع الوقت ما ظلت مختبراتها تستورده. نبني على مراحل: لا تبدأ مرحلة حتى تثبت التي قبلها جدواها، ولا نعلن ما لا نستطيع إثباته.",
                    ],
                },
                {
                    "type": "principles",
                    "tone": "mist",
                    "title": "خمسة مبادئ",
                    "intro": "حيث لا توجد قاعدة تفصيلية، تكون هذه المبادئ هي المرجع.",
                    "items": [
                        {"title": "الدليل قبل الطموح", "text": "لا ندّعي إلا ما نستطيع إثباته. البيانات والتحقق والنتائج تسبق الإعلان والخطة والوعد."},
                        {"title": "الملكية والمساءلة", "text": "لكل عمل مسؤول يُسأل عن النتيجة، لا عن النشاط وحده."},
                        {"title": "الجودة والامتثال من البداية", "text": "نلتزم بمعايير الجودة والمتطلبات التنظيمية منذ البدء، لا استدراكاً بعد أن يكتمل العمل."},
                        {"title": "السرعة مع الانضباط", "text": "نتحرك بسرعة داخل أولويات واضحة. لا ننتقل إلى مرحلة تالية قبل أن تثبت السابقة جدواها، ولا نبني قبل أن يثبت الطلب."},
                        {"title": "الوضوح والصراحة", "text": "نقول ما نعنيه، ونبيّن ما هو اتجاه وما ليس خدمة قائمة، ونذكر الحد قبل الوعد."},
                    ],
                },
                {
                    "type": "prose",
                    "title": "ما نركّز عليه",
                    "paragraphs": [
                        "نركّز عن قصد على الأقسام الثلاثة، حيث يبلغ علمنا وقدرتنا أقصى قوتهما اليوم. توظيف التقنية الحيوية في الزراعة والأمن الغذائي خارج نطاق عملنا. أما تصميم اللقاحات والناقلات النانوية فاهتمام علمي قد نبني عليه لاحقاً، وليس منتجاً ولا عملاً قائماً.",
                    ],
                },
                {
                    "type": "split",
                    "image": "team",
                    "alt": "ثلاثة مختصين يراجعون بيانات على حاسوب في مختبر",
                    "caption": "صورة تعبيرية. لا تمثّل موظفي الشركة ولا قيادتها.",
                    "title": "المساءلة عن النتيجة",
                    "paragraphs": [
                        "لكل نتيجة مالك يُسأل عنها. هذه الصفحة تعرّف بالشركة ومبادئها، ولا تعرض أفراداً؛ أسماء القيادة لم تُنشر هنا.",
                    ],
                    "reverse": True,
                },
            ],
        },
        "en": {
            "title": "About | BioSAND",
            "description": "Who BioSAND is: vision, mission, and the principles of the work. A Saudi company in Riyadh, commercially registered on 25 August 2026.",
            "kicker": "Riyadh",
            "heading": "About",
            "lede": "A Saudi company that brings data, science, and manufacturing into one chain, and puts evidence ahead of ambition.",
            "flagship_image": "hq",
            "flagship_alt": "An architectural concept of a BioSAND building at dusk, with a perforated facade and a water court",
            "flagship_caption": "Architectural concept. Not an existing headquarters and not an operating facility.",
            "flagship_concept": "Architectural Concept",
            "blocks": [
                {
                    "type": "prose",
                    "paragraphs": [
                        "BioSAND is a Saudi biotechnology and medical-AI company based in Riyadh. Through GenSAND, AiSAND, and ProSAND we are working so that health data and the life sciences become solutions developed in the Kingdom, rather than knowledge consumed from outside it.",
                    ],
                },
                {
                    "type": "quotes",
                    "tone": "mist",
                    "title": "Vision and mission",
                    "intro": "The work is guided by Saudi Vision 2030 and the National Biotechnology Strategy. That is guidance and alignment, not a claim of funding or a mandate.",
                    "items": [
                        {"label": "Our vision", "text": "A Kingdom that produces biological knowledge rather than consuming it."},
                        {"label": "Our mission", "text": "To turn health data and the life sciences into diagnostic, preventive, and therapeutic solutions that are developed and manufactured in Saudi Arabia."},
                    ],
                },
                {
                    "type": "split",
                    "image": "riyadh",
                    "alt": "The Riyadh skyline and Kingdom Tower from a laboratory window at sunset",
                    "caption": "Illustrative image of the Riyadh skyline from a laboratory window. Not company premises.",
                    "title": "The start",
                    "paragraphs": [
                        "The company was established in Riyadh. BIO SAND LLC received its commercial registration on 25 August 2026. That is the formal start.",
                        "BioSAND exists to bring genomics, medical AI, and biomanufacturing together, so the Kingdom can diagnose earlier, decide on firmer evidence, and in time manufacture what its laboratories have long imported. We build in stages: a stage does not begin until the one before it has proved its worth, and we do not announce what we cannot demonstrate.",
                    ],
                },
                {
                    "type": "principles",
                    "tone": "mist",
                    "title": "Five principles",
                    "intro": "Where there is no detailed rule, these principles are the reference.",
                    "items": [
                        {"title": "Evidence before ambition", "text": "We claim only what we can demonstrate. Data, validation, and results come before the announcement, the plan, and the promise."},
                        {"title": "Ownership and accountability", "text": "Every piece of work has a named owner, accountable for the result, not for activity alone."},
                        {"title": "Quality and compliance from the start", "text": "Quality standards and regulatory requirements are part of the work from the beginning, not a correction after it is finished."},
                        {"title": "Speed with discipline", "text": "We move quickly, inside clear priorities. We do not open a next stage until the previous one has proved its worth, and we do not build before demand is shown."},
                        {"title": "Clarity and candour", "text": "We say what we mean, we separate a direction from a service that exists, and we state the limit before the promise."},
                    ],
                },
                {
                    "type": "prose",
                    "title": "What we focus on",
                    "paragraphs": [
                        "We focus, deliberately, on the three divisions, where our science and our capability are strongest today. Using biotechnology for agriculture and food security is outside our scope. Vaccine design and nanocarriers are a scientific interest we may build on later. They are not a product and not current work.",
                    ],
                },
                {
                    "type": "split",
                    "image": "team",
                    "alt": "Three specialists reviewing data on a laptop in a laboratory",
                    "caption": "Illustrative image. These are not employees or leaders of the company.",
                    "title": "Accountable for the result",
                    "paragraphs": [
                        "Every result has an owner who answers for it. This page introduces the company and its principles. It does not introduce individuals; leadership names are not published here.",
                    ],
                    "reverse": True,
                },
            ],
        },
    },
    {
        "id": "divisions",
        "path": "divisions/",
        "crumb": {"ar": "أقسامنا", "en": "Divisions"},
        "ar": {
            "title": "أقسامنا | BioSAND",
            "description": "GenSAND وAiSAND وProSAND: ثلاثة أقسام مترابطة للجينوميات والذكاء الاصطناعي الطبي والبروتينات، تُبنى على مراحل.",
            "kicker": "سلسلة واحدة",
            "heading": "أقسامنا",
            "lede": "تُؤسَّس الأقسام معاً، ولا يكبر قسم إلا بعد أن يثبت ما بين يديه.",
            "blocks": [
                {
                    "type": "prose",
                    "paragraphs": [
                        "الجينوميات تُنتج البيانات، والذكاء الاصطناعي يحوّلها إلى دعم للقرار السريري، والبروتينات توفّر المواد التي يُراد أن تبدأ بها السلسلة داخل المملكة. الربط بين الأقسام تنظيمي وعلمي. لا يعني أن موافقةً على فحص تُجيز استخدام البيانات في قسم آخر.",
                    ],
                },
                {
                    "type": "cards",
                    "tone": "mist",
                    "items": [
                        {
                            "href": "gensand",
                            "index": "01",
                            "title": "GenSAND",
                            "image": "lab",
                            "alt": "تصور لمختبر جينوميات بصف من أجهزة التحليل. ليس مختبراً قائماً للشركة.",
                            "kicker": "الجينوميات والتشخيص الدقيق",
                            "text": "نبني قدرة المملكة على تحليل المعلومات الجينية وتفسيرها. نبدأ بخدمات تقودها الخبرة، ثم مختبر على مراحل بعد الترخيص، ثم تقنية تفسير نملكها.",
                            "more": "التفاصيل",
                        },
                        {
                            "href": "aisand",
                            "index": "02",
                            "title": "AiSAND",
                            "image": "imaging",
                            "alt": "تصور لشاشة عمل تعرض رسماً رمزياً للصدر. ليست واجهة المنتج ولا حالة مريض.",
                            "kicker": "الذكاء الاصطناعي الطبي",
                            "text": "منصة لدعم الطبيب بقراءة أوضح للأدلة. القرار له. التحقق يسبق الإعلان، والاعتماد يسبق أي استخدام سريري مُسوَّق.",
                            "more": "التفاصيل",
                        },
                        {
                            "href": "prosand",
                            "index": "03",
                            "title": "ProSAND",
                            "image": "proteins",
                            "alt": "تصور لقاعة خزانات حيوية. اتجاه نخطط له، وليست منشأة قائمة.",
                            "kicker": "البروتينات والتصنيع الحيوي",
                            "text": "مرحلة تأسيس لتصنيع إنزيمات وبروتينات بحثية محلياً. المجموعة المرشّحة خطة، لا كتالوج، ولا منشأة عاملة اليوم.",
                            "more": "التفاصيل",
                        },
                    ],
                },
                {
                    "type": "principles",
                    "title": "كيف يخدم القسم القسم الآخر",
                    "items": [
                        {"title": "من الجينوم إلى القرار", "text": "GenSAND يبني القدرة على قراءة البيانات الجينية وتفسيرها داخل المملكة. أي استخدام لاحق في البحث أو في النماذج يحتاج إذناً مستقلاً، ولا يُؤخذ من موافقة الفحص."},
                        {"title": "من البيانات إلى الطبيب", "text": "AiSAND هي الطبقة التي يُراد لها أن تعين الطبيب ضمن مساره. لا تستبدله، ولا تُسوَّق سريرياً قبل استيفاء مسار الهيئة العامة للغذاء والدواء."},
                        {"title": "من المادة إلى المختبر", "text": "ProSAND هي المواد التي نخطط لإنتاجها هنا، للاستخدام البحثي أولاً، وبعد ثبوت الطلب. لا منشأة تصنيع عاملة اليوم."},
                    ],
                },
                {
                    "type": "note",
                    "title": "حدّ واضح",
                    "paragraphs": [
                        "لا يُقدَّم تقرير جيني سريري قبل ترخيص وزارة الصحة. ولا تُسوَّق منصة AiSAND للاستخدام السريري قبل متطلبات الهيئة للبرمجيات التي تُعدّ أجهزة طبية. وأعمال البروتينات ما زالت خطة في مرحلة التأسيس.",
                    ],
                },
            ],
        },
        "en": {
            "title": "Divisions | BioSAND",
            "description": "GenSAND, AiSAND, and ProSAND: three connected divisions for genomics, medical AI, and proteins, built in stages.",
            "kicker": "One chain",
            "heading": "Divisions",
            "lede": "The divisions are established together. None of them grows until what it already holds has proved itself.",
            "blocks": [
                {
                    "type": "prose",
                    "paragraphs": [
                        "Genomics produces the data, artificial intelligence turns it into support for the clinical decision, and proteins supply the materials the chain is meant to start from inside the Kingdom. The link between divisions is organisational and scientific. Consent for a test does not authorise another division to use the data.",
                    ],
                },
                {
                    "type": "cards",
                    "tone": "mist",
                    "items": [
                        {
                            "href": "gensand",
                            "index": "01",
                            "title": "GenSAND",
                            "image": "lab",
                            "alt": "A concept of a genomics laboratory with a row of analysers. Not an operating company laboratory.",
                            "kicker": "Genomics and precision diagnostics",
                            "text": "We are building the Kingdom’s ability to analyse and interpret genetic information. Expert-led services first, then a laboratory in stages after licensing, then interpretation technology we own.",
                            "more": "Details",
                        },
                        {
                            "href": "aisand",
                            "index": "02",
                            "title": "AiSAND",
                            "image": "imaging",
                            "alt": "A concept workstation screen with a symbolic chest image. Not the product interface, and not a patient case.",
                            "kicker": "Medical AI",
                            "text": "A platform to give the physician a clearer reading of the evidence. The decision is theirs. Validation comes before any announcement, and authorisation before any marketed clinical use.",
                            "more": "Details",
                        },
                        {
                            "href": "prosand",
                            "index": "03",
                            "title": "ProSAND",
                            "image": "proteins",
                            "alt": "A concept of a bioreactor hall. A direction we plan, not an operating facility.",
                            "kicker": "Proteins and biomanufacturing",
                            "text": "A foundation stage for making research enzymes and proteins locally. The candidate set is a plan, not a catalogue, and there is no operating facility today.",
                            "more": "Details",
                        },
                    ],
                },
                {
                    "type": "principles",
                    "title": "How each division serves the others",
                    "items": [
                        {"title": "From the genome toward a decision", "text": "GenSAND builds the ability to read and interpret genomic data inside the Kingdom. Any later use in research or in models needs its own permission. It is not taken from consent for a test."},
                        {"title": "From data to the physician", "text": "AiSAND is the layer meant to assist the physician inside their own workflow. It does not replace them, and it is not marketed for clinical use before the Saudi Food and Drug Authority path for software that is a medical device."},
                        {"title": "From material to the laboratory", "text": "ProSAND is the materials we plan to produce here, for research use first, and only after demand is shown. There is no operating manufacturing facility today."},
                    ],
                },
                {
                    "type": "note",
                    "title": "A clear limit",
                    "paragraphs": [
                        "A clinical genetic report is not offered before a Ministry of Health licence. AiSAND is not marketed for clinical use before the Authority’s requirements for software that is a medical device. The protein work is still a plan, at the foundation stage.",
                    ],
                },
            ],
        },
    },
    {
        "id": "gensand",
        "path": "divisions/gensand/",
        "crumb": {"ar": "GenSAND", "en": "GenSAND"},
        "ar": {
            "title": "GenSAND | الجينوميات والتشخيص الدقيق | BioSAND",
            "description": "قسم GenSAND يبني قدرة تفسير المعلومات الجينية داخل المملكة: معلوماتية حيوية وإعادة تحليل، ثم مختبر بعد ترخيص وزارة الصحة، مع بقاء البيانات في المملكة.",
            "kicker": "الجينوميات والتشخيص الدقيق",
            "heading": "GenSAND",
            "lede": "قدرة المملكة على تحليل المعلومات الجينية وتفسيرها، تُبنى بتأنٍّ: خبرة أولاً، ثم مختبر، ثم تقنية تفسير نملكها.",
            "blocks": [
                {
                    "type": "split",
                    "reverse": True,
                    "image": "lab",
                    "alt": "تصور لمختبر جينوميات بصف من أجهزة التحليل. ليس مختبراً قائماً للشركة.",
                    "caption": "صورة تعبيرية. المشهد ليس مقراً للشركة ولا منشأة قائمة.",
                    "paragraphs": [
                        "طموح القسم بعيد: أن يعكس التشخيص خصائص المجتمع الذي يخدمه، لأن القراءة والتفسير يتمّان بقدرة داخل المملكة. لا نختصر الطريق. كل مرحلة تثبت جدواها قبل أن تبدأ التي تليها.",
                    ],
                },
                {
                    "type": "offers",
                    "tone": "mist",
                    "title": "ما يُبنى القسم عليه",
                    "items": [
                        {"title": "المعلوماتية الحيوية", "text": "تحليل البيانات الجينية لجهات سريرية وبحثية، على أيدي مختصين. هذه بداية المسار، قبل الاستثمار في مختبر."},
                        {"title": "إعادة التحليل", "text": "مراجعة نتائج جينية قائمة في ضوء معارف أحدث، حتى تبقى الفحوص السابقة مفيدة للرعاية."},
                        {"title": "التفسير", "text": "على المدى البعيد، تقنية خاصة بنا لتفسير النتائج الجينية، حتى يصدر الفهم عن قدرة سعودية."},
                    ],
                },
                {
                    "type": "stages",
                    "title": "كيف نبني القسم",
                    "intro": "لا تبدأ مرحلة حتى تُثبت سابقتها جدواها.",
                    "items": [
                        {"label": "المرحلة 1", "title": "الخدمات", "text": "نبدأ بالمعلوماتية الحيوية وإعادة التحليل، فنراكم الخبرة والعلاقة مع الجهات قبل أي استثمار في المختبر."},
                        {"label": "المرحلة 2", "title": "المختبر", "text": "مختبر داخل المملكة يُبنى على مراحل، بعد ترخيص وزارة الصحة. لا يُوسَّع إلا حين يبرّر الطلب والنتائج ذلك."},
                        {"label": "المدى البعيد", "title": "تقنية التفسير", "text": "تقنية تفسير مملوكة لنا، حتى تصدر الرؤى الجينية لمن يُعالَجون في المملكة عن قدرة سعودية."},
                    ],
                },
                {
                    "type": "note",
                    "title": "لا تقرير سريري قبل الترخيص",
                    "paragraphs": [
                        "لا يُقدَّم تقرير جيني سريري بوصفه خدمة متاحة قبل ترخيص وزارة الصحة. ترخيص نشاط بحثي، إن وُجد لاحقاً، لا يُجيز بنفسه إصدار تقرير يُبنى عليه قرار علاجي.",
                    ],
                },
                {
                    "type": "note",
                    "tone": "mist",
                    "title": "قاعدتنا في البيانات",
                    "paragraphs": [
                        "لا تُعامل البيانات الجينية أبداً بوصفها أصلاً تجارياً يُتصرَّف فيه بلا قيود. الموافقة على إجراء فحص لا تعني الموافقة على إعادة استخدام البيانات في البحث أو تدريب النماذج أو الترخيص. وتبقى البيانات داخل المملكة.",
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "title": "القيمة المستهدفة",
                    "intro": "هذه غايات القسم حين تكتمل القدرة، لا وعود قائمة اليوم.",
                    "items": [
                        {"title": "للأطباء", "text": "نتائج جينية مفسَّرة للمرضى الذين يعالجونهم."},
                        {"title": "للمملكة", "text": "بيانات جينية وخبرات تبقى في المملكة العربية السعودية."},
                        {"title": "للشركة", "text": "الأساس الذي يمكن أن تبني عليه AiSAND دعماً للقرار، داخل حدود الموافقة والاعتماد، لا خارجها."},
                    ],
                },
            ],
        },
        "en": {
            "title": "GenSAND | Genomics and precision diagnostics | BioSAND",
            "description": "GenSAND is building in-Kingdom interpretation of genetic information: bioinformatics and reanalysis first, then a laboratory after a Ministry of Health licence. Data stays in the Kingdom.",
            "kicker": "Genomics and precision diagnostics",
            "heading": "GenSAND",
            "lede": "The Kingdom’s ability to analyse and interpret genetic information, built deliberately: expertise first, then a laboratory, then interpretation technology we own.",
            "blocks": [
                {
                    "type": "split",
                    "reverse": True,
                    "image": "lab",
                    "alt": "A concept of a genomics laboratory with a row of analysers. Not an operating company laboratory.",
                    "caption": "Illustrative image. This is not company premises, and it is not an operating facility.",
                    "paragraphs": [
                        "The division’s long aim is that diagnosis reflects the community it serves, because the reading and the interpretation are done with a capability inside the Kingdom. We do not skip ahead. Each stage proves its worth before the next begins.",
                    ],
                },
                {
                    "type": "offers",
                    "tone": "mist",
                    "title": "What the division is built on",
                    "items": [
                        {"title": "Bioinformatics", "text": "Analysis of genomic data for clinical and research organisations, by specialists. This is the start of the path, before any investment in a laboratory."},
                        {"title": "Reanalysis", "text": "Review of existing genetic results in the light of newer knowledge, so earlier tests remain useful to care."},
                        {"title": "Interpretation", "text": "Over the longer term, our own technology for interpreting genetic results, so the understanding comes from a Saudi capability."},
                    ],
                },
                {
                    "type": "stages",
                    "title": "How we build it",
                    "intro": "A stage does not begin until the one before it has proved its worth.",
                    "items": [
                        {"label": "Stage 1", "title": "Services", "text": "We begin with bioinformatics and reanalysis, and build experience and relationships before any investment in a laboratory."},
                        {"label": "Stage 2", "title": "The laboratory", "text": "A laboratory inside the Kingdom, built in stages, after a Ministry of Health licence. A stage is widened only when demand and results justify it."},
                        {"label": "Longer term", "title": "Interpretation technology", "text": "Interpretation technology we own, so genetic insight for people treated in the Kingdom can come from a Saudi capability."},
                    ],
                },
                {
                    "type": "note",
                    "title": "No clinical report before the licence",
                    "paragraphs": [
                        "A clinical genetic report is not offered as an available service before a Ministry of Health licence. A research authorisation, if one exists later, does not by itself allow a report on which a treatment decision is based.",
                    ],
                },
                {
                    "type": "note",
                    "tone": "mist",
                    "title": "Our rule on data",
                    "paragraphs": [
                        "Genomic data is never treated as a commercial asset that can be used without limit. Consent to a test is not consent to reuse the data for research, model training, or licensing. The data stays in the Kingdom.",
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "title": "The value we are aiming at",
                    "intro": "These are the division’s aims once the capability is in place, not promises that hold today.",
                    "items": [
                        {"title": "For physicians", "text": "Interpreted genetic results for the patients they treat."},
                        {"title": "For the Kingdom", "text": "Genomic data and expertise that remain in Saudi Arabia."},
                        {"title": "For BioSAND", "text": "The foundation on which AiSAND could support a decision, inside the limits of consent and authorisation, not outside them."},
                    ],
                },
            ],
        },
    },
    {
        "id": "aisand",
        "path": "divisions/aisand/",
        "crumb": {"ar": "AiSAND", "en": "AiSAND"},
        "ar": {
            "title": "AiSAND | الذكاء الاصطناعي الطبي | BioSAND",
            "description": "AiSAND منصة تساعد الطبيب ولا تحلّ محلّه. لا نعلن عن قدرة قبل التحقق، ولا نسوّق استخداماً سريرياً قبل متطلبات الهيئة العامة للغذاء والدواء.",
            "kicker": "الذكاء الاصطناعي الطبي",
            "heading": "AiSAND",
            "lede": "منصة تساعد الطبيب ولا تحلّ محلّه. القرار السريري يبقى له.",
            "blocks": [
                {
                    "type": "split",
                    "image": "imaging",
                    "alt": "تصور لشاشة عمل تعرض رسماً رمزياً للصدر. ليست واجهة المنتج ولا حالة مريض.",
                    "caption": "صورة تعبيرية. ليست واجهة المنصة، ولا حالة مريض، والقرار السريري يبقى للطبيب.",
                    "paragraphs": [
                        "نطوّر AiSAND لتقرأ الأدلة التي يعتمد عليها الطبيب، من التصوير والتقارير المخبرية وعلم الأمراض، ومع الوقت التقارير الجينية، ولتقدّم دعماً واضحاً ومتّسقاً. القرار نفسه لا ينتقل إلى البرمجية.",
                        "في هذه الصفحة نصف اتجاه المنصة وحدودها. لا نسمّي وحدة بعينها، ولا نعرض أي وحدة على أنها خدمة سريرية متاحة اليوم. ما لم يُتحقق منه لا يُعلَن، وما لم يُعتمد لا يُوسَّع.",
                    ],
                },
                {
                    "type": "stages",
                    "tone": "mist",
                    "title": "المسار",
                    "intro": "لا نعلن عن قدرة قبل التحقق منها، ولا نوسّع نطاقها قبل اعتمادها.",
                    "items": [
                        {"label": "أولاً", "title": "الإثبات قبل الإعلان", "text": "أي وصف علني يبقى عند حدود ما تم التحقق منه. هذه النسخة من الموقع لا تنسب إلى المنصة وحدة مكتملة بوصفها منتجاً سريرياً."},
                        {"label": "ثم", "title": "الأدلة مجتمعة", "text": "الاتجاه أن تُقرأ نتائج المختبر وتقارير علم الأمراض مع ما يتوفر من أدلة أخرى، لا متفرقة. التوسّع لا يسبق الاعتماد."},
                        {"label": "الهدف", "title": "الكشف المبكر", "text": "أن تنبّه المنصة إلى المرض مبكراً وتقدّر المخاطر، ويبقى القرار للطبيب. هذا هدف، لا قدرة ندّعيها اليوم."},
                    ],
                },
                {
                    "type": "note",
                    "title": "المسار التنظيمي",
                    "paragraphs": [
                        "نطوّر المنصة لتستوفي متطلبات الهيئة العامة للغذاء والدواء للبرمجيات التي تُعدّ أجهزة طبية. لا استخدام سريري مُسوَّق قبل ذلك المسار. وإتمام برنامج تجريبي، إن وُثّق لاحقاً بوثيقة رسمية، ليس ترخيصاً ولا اعتماداً ولا موافقة على التسويق.",
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "title": "القيمة المستهدفة",
                    "intro": "ما يُراد للمنصة أن تقدّمه بعد التحقق والاعتماد.",
                    "items": [
                        {"title": "للأطباء", "text": "قراءة ثانية متّسقة لبيانات معقّدة، ضمن مسار العمل السريري لا خارجه."},
                        {"title": "للمرضى", "text": "كشف أبكر حين تكتمل الأدلة والاعتماد. ليس وعداً قائماً اليوم."},
                        {"title": "للشركة", "text": "الطبقة التي تربط العمل الجينومي بقراءة الطبيب، بعد التحقق، وداخل حدود الموافقة."},
                    ],
                },
            ],
        },
        "en": {
            "title": "AiSAND | Medical AI | BioSAND",
            "description": "AiSAND is a platform that helps the physician and does not replace them. We do not announce a capability before it is validated, or market clinical use before the Saudi Food and Drug Authority’s requirements are met.",
            "kicker": "Medical AI",
            "heading": "AiSAND",
            "lede": "A platform that helps the physician and does not take their place. The clinical decision stays with them.",
            "blocks": [
                {
                    "type": "split",
                    "image": "imaging",
                    "alt": "A concept workstation screen with a symbolic chest image. Not the product interface, and not a patient case.",
                    "caption": "Illustrative image. Not the product interface, and not a patient case. The clinical decision stays with the physician.",
                    "paragraphs": [
                        "AiSAND is being developed to read the evidence a physician already relies on — imaging, laboratory reports, and pathology, and in time genomic reports — and to offer clear, consistent support. The decision itself does not move to the software.",
                        "On this page we describe the direction of the platform and its limits. We do not name one module as first, and we do not present any module as a clinical service available today. What has not been validated is not announced, and what has not been authorised is not widened.",
                    ],
                },
                {
                    "type": "stages",
                    "tone": "mist",
                    "title": "The path",
                    "intro": "We do not announce a capability before it is validated, and we do not widen its scope before it is authorised.",
                    "items": [
                        {"label": "First", "title": "Proof before announcement", "text": "Any public description stays inside what has been validated. This version of the site does not attribute a finished module to the platform as a clinical product."},
                        {"label": "Then", "title": "Evidence read together", "text": "The direction is that laboratory results and pathology reports are read with whatever other evidence is available, not in isolation. Widening the scope does not come before authorisation."},
                        {"label": "The aim", "title": "Earlier detection", "text": "That the platform flags disease earlier and estimates risk, while the decision stays with the physician. This is an aim, not a capability we claim today."},
                    ],
                },
                {
                    "type": "note",
                    "title": "The regulatory path",
                    "paragraphs": [
                        "We are developing the platform to meet the requirements of the Saudi Food and Drug Authority for software that is a medical device. There is no marketed clinical use before that path. Completing a trial programme, were that later set down in an official document, is not a licence, an authorisation, or permission to market.",
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "title": "The value we are aiming at",
                    "intro": "What the platform is meant to offer after validation and authorisation.",
                    "items": [
                        {"title": "For physicians", "text": "A consistent second reading of complex data, inside the clinical workflow, not outside it."},
                        {"title": "For patients", "text": "Earlier detection once the evidence and the authorisation are in place. Not a promise that holds today."},
                        {"title": "For BioSAND", "text": "The layer that connects the genomic work to the physician’s reading, after validation, and inside the limits of consent."},
                    ],
                },
            ],
        },
    },
    {
        "id": "prosand",
        "path": "divisions/prosand/",
        "crumb": {"ar": "ProSAND", "en": "ProSAND"},
        "ar": {
            "title": "ProSAND | البروتينات والتصنيع الحيوي | BioSAND",
            "description": "ProSAND في مرحلة التأسيس. نخطط لتصنيع إنزيمات وبروتينات بحثية داخل المملكة بعد ثبوت الطلب. لا منشأة عاملة ولا منتجات جاهزة.",
            "kicker": "البروتينات والتصنيع الحيوي",
            "heading": "ProSAND",
            "lede": "مواد نخطط لتصنيعها في المملكة، للاستخدام البحثي، بعد أن يثبت الطلب.",
            "status": "في مرحلة التأسيس",
            "blocks": [
                {
                    "type": "prose",
                    "paragraphs": [
                        "تعتمد مختبرات في المملكة على إنزيمات وبروتينات بحثية تُستورد، فتطول مدد التوريد وتضعف سلسلة التبريد. يعمل هذا القسم على أن تُنتَج هذه المواد محلياً، ليجد البحث والتشخيص إمداداً أسرع وأكثر ثباتاً حين تقوم القدرة.",
                        "نحن في مرحلة التأسيس. لا منشأة تصنيع عاملة، ولا منتجات جاهزة للبيع. ما يلي مجموعة مرشّحة يحسم الدليل أول بنودها. هي خطة، لا كتالوج.",
                    ],
                },
                {
                    "type": "split",
                    "tone": "mist",
                    "image": "proteins",
                    "alt": "تصور لقاعة خزانات حيوية. اتجاه نخطط له، وليست منشأة قائمة.",
                    "caption": "تصور لقاعة خزانات حيوية. اتجاه نخطط له، وليست منشأة قائمة للشركة.",
                    "title": "لا نبني قبل الدليل",
                    "paragraphs": [
                        "لا نوسّع مجموعة المنتجات إلا بعد ثبوت الطلب، ونبني القدرة التصنيعية خطوة خطوة. لا نُنشئ خط إنتاج قبل أن يُوثَّق الطلب.",
                        "يبدأ الاختيار بما تحتاجه أعمال البيولوجيا الجزيئية اليومية في المختبر، لا بمنتج علاجي جاهز.",
                    ],
                },
                {
                    "type": "stages",
                    "title": "المجموعة المرشّحة",
                    "intro": "كلها للاستخدام البحثي، ونخطط لتصنيعها محلياً. لا يُحسم البند الأول إلا بدليل على الطلب.",
                    "items": [
                        {"label": "الإطلاق", "title": "ما نخطط للبدء به", "text": "إنزيم بلمرة Taq، وإنزيم Taq ذو البدء الساخن، ومزيجان رئيسيان لتفاعل qPCR، ومحاليل استخلاص، وخدمة تعبير بروتيني حسب الطلب."},
                        {"label": "التالي", "title": "بعد أن تترسّخ مجموعة البداية", "text": "مثبّط RNase وإنزيم النسخ العكسي MMLV، لتوسيع العمل على الحمض النووي الريبي."},
                        {"label": "لاحقاً", "title": "عند ثبوت الطلب فقط", "text": "بروتينات متقدمة وعلاجية. لا ندخل هذا المجال في المرحلة الحالية، ولا قبل أن تبرّر الأدلة الخطوة."},
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "tone": "mist",
                    "title": "القيمة المستهدفة",
                    "intro": "تتحقق هذه القيمة إذا قام الإنتاج. ليست وصفاً لعرض قائم.",
                    "items": [
                        {"title": "للمختبرات", "text": "مدد توريد أقصر، وإمداد أقل ارتهاناً بسلاسل تبريد طويلة."},
                        {"title": "للمملكة", "text": "قدرة محلية في مواد كانت تُستورَد."},
                        {"title": "للشركة", "text": "المواد التي يُراد أن تبدأ بها السلسلة، من المختبر إلى القرار السريري، حين تثبت الجدوى."},
                    ],
                },
            ],
        },
        "en": {
            "title": "ProSAND | Proteins and biomanufacturing | BioSAND",
            "description": "ProSAND is at the foundation stage. We plan to manufacture research-use enzymes and proteins in the Kingdom once demand is shown. No operating facility and no finished products.",
            "kicker": "Proteins and biomanufacturing",
            "heading": "ProSAND",
            "lede": "Materials we plan to manufacture in the Kingdom, for research use, once demand is shown.",
            "status": "Foundation stage",
            "blocks": [
                {
                    "type": "prose",
                    "paragraphs": [
                        "Laboratories in the Kingdom depend on imported research enzymes and proteins. Lead times are long, and the cold chain is fragile. This division is working so these materials can be produced locally, and research and diagnostics can count on a faster, steadier supply once the capability exists.",
                        "We are at the foundation stage. There is no operating manufacturing facility, and there are no finished products for sale. What follows is a candidate set. Evidence will decide its first items. It is a plan, not a catalogue.",
                    ],
                },
                {
                    "type": "split",
                    "tone": "mist",
                    "image": "proteins",
                    "alt": "A concept of a bioreactor hall. A direction we plan, not an operating facility.",
                    "caption": "A concept of a bioreactor hall. The direction we plan, not an operating company facility.",
                    "title": "We do not build before the evidence",
                    "paragraphs": [
                        "We do not widen the product set until demand is shown, and we build manufacturing capacity step by step. We do not put a production line in place before demand is documented.",
                        "The choice starts with what day-to-day molecular biology in the laboratory needs, not with a finished therapeutic product.",
                    ],
                },
                {
                    "type": "stages",
                    "title": "The candidate set",
                    "intro": "All of it is for research use, and we plan to manufacture it locally. The first item is not chosen until there is evidence of demand.",
                    "items": [
                        {"label": "Launch", "title": "What we plan to start with", "text": "Taq polymerase and hot-start Taq, two qPCR master mixes, extraction solutions, and a made-to-order protein expression service."},
                        {"label": "Next", "title": "After the opening set is established", "text": "An RNase inhibitor and MMLV reverse transcriptase, to extend work on RNA."},
                        {"label": "Later", "title": "Only once demand is shown", "text": "Advanced and therapeutic proteins. We do not enter that field in the current stage, and not before the evidence justifies the step."},
                    ],
                },
                {
                    "type": "principles",
                    "columns": True,
                    "tone": "mist",
                    "title": "The value we are aiming at",
                    "intro": "This value holds if production is established. It is not a description of an offer that exists today.",
                    "items": [
                        {"title": "For laboratories", "text": "Shorter lead times, and a supply less tied to long cold chains."},
                        {"title": "For the Kingdom", "text": "A local capability in materials that have been imported."},
                        {"title": "For BioSAND", "text": "The materials the chain is meant to start from, from the laboratory toward the clinical decision, once the case is proved."},
                    ],
                },
            ],
        },
    },
    {
        "id": "commitments",
        "path": "commitments/",
        "crumb": {"ar": "التزاماتنا", "en": "Commitments"},
        "ar": {
            "title": "التزاماتنا | BioSAND",
            "description": "التزامات BioSAND في سيادة البيانات ونظام حماية البيانات الشخصية وحدود الموافقة والجودة والامتثال. الدليل يسبق البناء.",
            "kicker": "ثقة غير قابلة للتفاوض",
            "heading": "التزاماتنا",
            "lede": "الثقة أساس التعامل مع البيانات والجهات والمرضى. هذه المعايير تسري على كل قسم.",
            "blocks": [
                {
                    "type": "principles",
                    "items": [
                        {"title": "سيادة البيانات والخصوصية", "text": "نتعامل مع البيانات الشخصية والصحية وفق نظام حماية البيانات الشخصية في المملكة. تبقى البيانات داخل المملكة، ويقتصر الوصول على من يحتاجه العمل، ولكل استخدام غرض مشروع."},
                        {"title": "حدود الموافقة", "text": "الموافقة المقدَّمة لفحص أو خدمة تقتصر على ذلك الغرض. ليست إذناً بإعادة استخدام البيانات في البحث أو تدريب النماذج أو الترخيص."},
                        {"title": "السرية", "text": "المعلومات المتعلقة بالمرضى والجهات المتعاونة والخطط غير المعلنة تبقى داخل الشركة، ما لم يُؤذن بمشاركتها."},
                        {"title": "الجودة والامتثال منذ البداية", "text": "ما ننوي عرضه في مسار سريري يُطوَّر ليستوفي متطلبات الهيئة العامة للغذاء والدواء، ومنها متطلبات البرمجيات التي تُعدّ أجهزة طبية. برنامج تجريبي ليس ترخيصاً ولا اعتماداً ولا شهادة."},
                        {"title": "الدليل قبل البناء", "text": "نثبت الطلب أولاً ثم نبني. لا ننتقل إلى توسع كبير قبل دليله، ولا ننشر هنا التفاصيل المالية الداخلية للشركة."},
                        {"title": "وضوح ما هو قائم", "text": "نفرّق في العلن بين الاتجاه والخدمة المتاحة. التقرير السريري ينتظر ترخيص وزارة الصحة. المنصة لا تُسوَّق سريرياً قبل مسارها. البروتينات خطة في مرحلة التأسيس."},
                    ],
                },
                {
                    "type": "note",
                    "title": "أين تُقرأ التفاصيل",
                    "paragraphs": [
                        "سياسة الخصوصية توضّح ما يجمعه هذا الموقع اليوم، وهو قليل ومتعمد. الشروط توضّح أن الصفحات تعريف بالشركة، لا عرض طبي ولا عقد توريد.",
                    ],
                },
                {
                    "type": "related",
                    "title": "صفحات ذات صلة",
                    "links": [("privacy", "الخصوصية"), ("terms", "الشروط"), ("contact", "تواصلوا معنا")],
                },
            ],
        },
        "en": {
            "title": "Commitments | BioSAND",
            "description": "BioSAND’s commitments on data sovereignty, the Personal Data Protection Law, the limits of consent, and quality and compliance. Evidence comes before building.",
            "kicker": "Trust is not negotiable",
            "heading": "Commitments",
            "lede": "Trust is the basis of how we handle data, organisations, and patients. These standards apply to every division.",
            "blocks": [
                {
                    "type": "principles",
                    "items": [
                        {"title": "Data sovereignty and privacy", "text": "Personal and health data are handled under the Kingdom’s Personal Data Protection Law. Data stays in the Kingdom, access is limited to people who need it for the work, and every use has a legitimate purpose."},
                        {"title": "The limits of consent", "text": "Consent given for a test or a service covers that purpose alone. It is not permission to reuse the data for research, model training, or licensing."},
                        {"title": "Confidentiality", "text": "Information about patients, collaborating organisations, and plans that have not been made public stays inside the company, unless sharing has been authorised."},
                        {"title": "Quality and compliance from the start", "text": "What we intend to offer on a clinical path is developed to meet the requirements of the Saudi Food and Drug Authority, including the requirements for software that is a medical device. A trial programme is not a licence, an authorisation, or a certificate."},
                        {"title": "Evidence before building", "text": "We prove demand first, then we build. We do not move to a large expansion before its evidence, and we do not publish the company’s internal financial controls here."},
                        {"title": "Clarity about what exists", "text": "In public we separate a direction from an available service. A clinical report waits for a Ministry of Health licence. The platform is not marketed clinically before its path. The protein work is a plan, at the foundation stage."},
                    ],
                },
                {
                    "type": "note",
                    "title": "Where the detail sits",
                    "paragraphs": [
                        "The privacy page explains what this website collects today, which is little, and on purpose. The terms explain that these pages introduce the company. They are not medical advice and not a supply contract.",
                    ],
                },
                {
                    "type": "related",
                    "title": "Related pages",
                    "links": [("privacy", "Privacy"), ("terms", "Terms"), ("contact", "Contact")],
                },
            ],
        },
    },
    {
        "id": "contact",
        "path": "contact/",
        "crumb": {"ar": "تواصلوا معنا", "en": "Contact"},
        "ar": {
            "title": "تواصلوا معنا | BioSAND",
            "description": "التواصل مع BioSAND في الرياض للتعاون البحثي والتوريد والاستفسار العام. البريد والعنوان الوطني ورقم السجل بانتظار الاعتماد.",
            "kicker": "الرياض",
            "heading": "تواصلوا معنا",
            "lede": "للتعاون البحثي، ولمسار التوريد في مراحله اللاحقة، وللاستفسار العام.",
            "blocks": [{"type": "contact"}],
        },
        "en": {
            "title": "Contact | BioSAND",
            "description": "Contact BioSAND in Riyadh about research collaboration, future supply, or a general enquiry. Email, national address, and registration number are awaiting confirmation.",
            "kicker": "Riyadh",
            "heading": "Contact",
            "lede": "For research collaboration, for a later supply conversation, and for a general enquiry.",
            "blocks": [{"type": "contact"}],
        },
    },
    {
        "id": "privacy",
        "path": "privacy/",
        "crumb": {"ar": "الخصوصية", "en": "Privacy"},
        "ar": {
            "title": "الخصوصية | BioSAND",
            "description": "سياسة خصوصية مبدئية لموقع BioSAND وفق نظام حماية البيانات الشخصية. هذه النسخة لا ترسل النموذج إلى خادم ولا تستخدم تتبعًا.",
            "kicker": "نص مبدئي",
            "heading": "الخصوصية",
            "lede": "كيف تتعامل هذه النسخة من الموقع مع البيانات، وما الذي تلتزمه الشركة خارج الصفحات.",
            "blocks": [
                {
                    "type": "legal",
                    "banner": "نص مبدئي يُراجَع قانونياً قبل اعتماده النهائي. لا يُعدّ بذاته إشعاراً نظامياً مكتملاً.",
                    "sections": [
                        {"title": "من نحن", "paragraphs": ["المتحكم في بيانات هذا الموقع هو BIO SAND LLC (BioSAND)، في الرياض، المملكة العربية السعودية. التواصل: %%EMAIL%%."]},
                        {"title": "ما الذي يجمعه الموقع اليوم", "paragraphs": ["لا نستخدم في هذه النسخة ملفات تتبع، ولا أدوات تحليل من طرف ثالث، ولا خطوطاً تُجلب من خادم خارجي. نموذج التواصل لا يُرسل إلى خادم. ما تكتبونه فيه يبقى في متصفحكم ولا يصلنا."]},
                        {"title": "إذا فُعّل البريد لاحقاً", "paragraphs": ["سنطلب الاسم والجهة ونوع الطلب ونص الرسالة، لغرض واحد هو الرد على ما أرسلتم. لا نبيع البيانات الشخصية، ولا نستخدم رسائل الموقع لتدريب نماذج. نحتفظ بالرسالة للمدة اللازمة للرد ولأي التزام نظامي، ثم نحذفها أو نخفي هويتها حيث يلزم."]},
                        {"title": "البيانات الصحية والجينية", "paragraphs": ["هذه الصفحة لا تجمع بيانات صحية. حين نتعامل مع بيانات شخصية أو صحية أو جينية في أعمال الأقسام، نعالجها وفق نظام حماية البيانات الشخصية، وتبقى داخل المملكة، وتُقيَّد الموافقة بالغرض الذي أُعطيت له. موافقة الفحص أو الخدمة ليست إذناً بالبحث أو بتدريب النماذج أو بالترخيص."]},
                        {"title": "حقوق صاحب البيانات", "paragraphs": ["وفقاً للنظام، يحق لصاحب البيانات طلب الاطلاع والتصحيح والإتلاف في الحدود التي يقررها النظام. تُمارَس هذه الحقوق عبر %%EMAIL%% عند اعتماد البريد."]},
                        {"title": "ملفات الارتباط", "paragraphs": ["لا نضع ملفات ارتباط غير ضرورية. الانتقال بين العربية والإنجليزية يتم بروابط بين الصفحات، لا بملف تتبّع."]},
                        {"title": "تاريخ النسخة", "paragraphs": ["نُشر هذا النص في 17 ديسمبر 2026 مع النسخة الأولى من الموقع. يُحدَّث التاريخ عند المراجعة القانونية."]},
                    ],
                }
            ],
        },
        "en": {
            "title": "Privacy | BioSAND",
            "description": "A preliminary privacy notice for the BioSAND website, aligned with the Personal Data Protection Law. This version does not send the form to a server and does not use tracking.",
            "kicker": "Preliminary text",
            "heading": "Privacy",
            "lede": "How this version of the site handles data, and what the company commits to beyond these pages.",
            "blocks": [
                {
                    "type": "legal",
                    "banner": "A preliminary text, to be reviewed by counsel before it is adopted. It is not, by itself, a complete statutory notice.",
                    "sections": [
                        {"title": "Who we are", "paragraphs": ["The controller for this website is BIO SAND LLC (BioSAND), in Riyadh, Saudi Arabia. Contact: %%EMAIL%%."]},
                        {"title": "What the site collects today", "paragraphs": ["This version does not use tracking files, third-party analytics, or fonts loaded from an external server. The contact form is not sent to a server. What you type stays in your browser and does not reach us."]},
                        {"title": "If email is switched on later", "paragraphs": ["We would ask for your name, organisation, request type, and message, for one purpose: to reply. We do not sell personal data, and we do not use website messages to train models. A message is kept for as long as the reply and any legal duty require, then deleted or de-identified where that is required."]},
                        {"title": "Health and genomic data", "paragraphs": ["This page does not collect health data. When the divisions handle personal, health, or genomic data, we process it under the Personal Data Protection Law, it stays in the Kingdom, and consent is limited to the purpose for which it was given. Consent for a test or a service is not permission for research, model training, or licensing."]},
                        {"title": "Your rights", "paragraphs": ["Under the law, a person may request access, correction, and destruction within the limits the law sets. Those rights are exercised through %%EMAIL%% once the mailbox is confirmed."]},
                        {"title": "Cookies", "paragraphs": ["We do not set non-essential cookies. Moving between Arabic and English is a link between pages, not a tracking file."]},
                        {"title": "Version date", "paragraphs": ["This text was published on 17 December 2026 with the first version of the site. The date will be updated when the legal review is done."]},
                    ],
                }
            ],
        },
    },
    {
        "id": "terms",
        "path": "terms/",
        "crumb": {"ar": "الشروط", "en": "Terms"},
        "ar": {
            "title": "الشروط | BioSAND",
            "description": "شروط مبدئية لاستخدام موقع BioSAND التعريفي. الصفحات ليست استشارة طبية ولا عقد توريد، والمنتجات التصنيعية غير قائمة.",
            "kicker": "نص مبدئي",
            "heading": "الشروط",
            "lede": "شروط استخدام هذا الموقع التعريفي. نص يُراجَع قبل الاعتماد النهائي.",
            "blocks": [
                {
                    "type": "legal",
                    "banner": "نص مبدئي للموقع التعريفي، ويُراجَع قبل الاعتماد. لا يُنشئ بذاته التزاماً تعاقدياً.",
                    "sections": [
                        {"title": "طبيعة الموقع", "paragraphs": ["يعرّف الموقع بشركة BioSAND. زيارته لا تنشئ عقد توريد، ولا علاقة علاجية، ولا عرضاً ملزماً بالبيع."]},
                        {"title": "ليس استشارة طبية", "paragraphs": ["المحتوى معلومات عن اتجاه الشركة. ليس تشخيصاً ولا وصفة. القرار السريري للطبيب المختص وحده."]},
                        {"title": "ما هو اتجاه وما هو غير متاح", "paragraphs": ["خدمات التقرير الجيني السريري لا تُعرض قبل ترخيص وزارة الصحة. منصة AiSAND ليست، في هذه المرحلة، جهازاً طبياً مصرَّحاً بتسويقه، ولا تُقدَّم للاستخدام السريري قبل استيفاء متطلبات الهيئة العامة للغذاء والدواء. أعمال البروتينات في مرحلة التأسيس: لا منشأة تصنيع عاملة، ولا منتجات جاهزة للبيع."]},
                        {"title": "الملكية", "paragraphs": ["نصوص الموقع واسم BioSAND وأسماء GenSAND وAiSAND وProSAND تخص الشركة. لا يجوز نسخها لغرض تجاري بغير إذن. الصور في هذه النسخة تعبيرية."]},
                        {"title": "حدّ العناية", "paragraphs": ["نحرص على دقة ما ننشر، ولا نضمن خلو الصفحات من السهو. المعلومات تتغير حين تُعتمد الوقائع، وتُقرأ بحسب تاريخ النسخة."]},
                        {"title": "النظام", "paragraphs": ["تخضع هذه الشروط لأنظمة المملكة العربية السعودية."]},
                        {"title": "تاريخ النسخة", "paragraphs": ["17 ديسمبر 2026."]},
                    ],
                }
            ],
        },
        "en": {
            "title": "Terms | BioSAND",
            "description": "Preliminary terms for the BioSAND introductory website. The pages are not medical advice or a supply contract, and manufacturing products are not yet available.",
            "kicker": "Preliminary text",
            "heading": "Terms",
            "lede": "Terms of use for this introductory website. A text to be reviewed before it is finally adopted.",
            "blocks": [
                {
                    "type": "legal",
                    "banner": "A preliminary text for an introductory site, to be reviewed before it is adopted. It does not by itself create a contract.",
                    "sections": [
                        {"title": "What the site is", "paragraphs": ["The site introduces BioSAND. Visiting it does not create a supply contract, a care relationship, or a binding offer to sell."]},
                        {"title": "Not medical advice", "paragraphs": ["The content is information about the company’s direction. It is not a diagnosis or a prescription. The clinical decision belongs to the treating physician alone."]},
                        {"title": "What is a direction, and what is not available", "paragraphs": ["Clinical genetic reporting is not offered before a Ministry of Health licence. AiSAND is not, at this stage, a medical device authorised for marketing, and it is not offered for clinical use before the requirements of the Saudi Food and Drug Authority are met. The protein work is at the foundation stage: there is no operating manufacturing facility, and there are no finished products for sale."]},
                        {"title": "Ownership", "paragraphs": ["The text of the site, the name BioSAND, and the names GenSAND, AiSAND, and ProSAND belong to the company. They may not be copied for a commercial purpose without permission. The photographs in this version are illustrative."]},
                        {"title": "Care, and its limit", "paragraphs": ["We take care with what we publish, and we do not guarantee that the pages are free of omission. Information changes as facts are confirmed, and it should be read as of the version date."]},
                        {"title": "Governing law", "paragraphs": ["These terms are governed by the laws of the Kingdom of Saudi Arabia."]},
                        {"title": "Version date", "paragraphs": ["17 December 2026."]},
                    ],
                }
            ],
        },
    },
]
