"""Business presets. Add a business by copying the 'jewelry' entry. Mirrors the BizSeed WordPress plugin."""
LANGS = ("fa", "ar", "en", "hy")
LOCALE = {"fa": "fa_IR", "ar": "ar_AA", "en": "en_US", "hy": "hy_AM"}


def L(fa, ar, en, hy):
    return {"fa": fa, "ar": ar, "en": en, "hy": hy}


BUSINESSES = {
    "jewelry": {
        "cats": {
            "rings": {"q": "gold ring jewelry", "w": (2, 6), "p": L("انگشتر", "خواتم", "Rings", "Մատանիներ"), "s": L("انگشتر", "خاتم", "Ring", "Մատանի")},
            "necklaces": {"q": "gold necklace jewelry", "w": (4, 14), "p": L("گردنبند", "قلادات", "Necklaces", "Վզնոցներ"), "s": L("گردنبند", "قلادة", "Necklace", "Վզնոց")},
            "earrings": {"q": "gold earrings jewelry", "w": (1.5, 5), "p": L("گوشواره", "أقراط", "Earrings", "Ականջօղեր"), "s": L("گوشواره", "أقراط", "Earrings", "Ականջօղեր")},
            "bracelets": {"q": "gold bracelet jewelry", "w": (5, 18), "p": L("دستبند", "أساور", "Bracelets", "Ապարանջաններ"), "s": L("دستبند", "سوار", "Bracelet", "Ապարանջան")},
            "wedding": {"q": "wedding rings gold", "w": (8, 30), "p": L("ست عروسی", "مجموعة الزفاف", "Wedding", "Հարսանեկան"), "s": L("ست عروسی", "طقم زفاف", "Wedding Set", "Հարսանեկան հավաքածու")},
            "mens": {"q": "men gold ring jewelry", "w": (4, 12), "p": L("مجموعه آقایان", "مجموعة الرجال", "Men’s Collection", "Տղամարդկանց հավաքածու"), "s": L("انگشتر مردانه", "خاتم رجالي", "Men’s Ring", "Տղամարդու մատանի")},
            "gifts": {"q": "jewelry gift box", "w": (3, 10), "p": L("هدیه", "هدايا", "Gifts", "Նվերներ"), "s": L("ست هدیه", "طقم هدية", "Gift Set", "Նվերի հավաքածու")},
        },
        "styles": [
            L("لونا", "لونا", "Luna", "Լունա"), L("آریا", "آريا", "Aria", "Արիա"),
            L("استلا", "ستيلا", "Stella", "Ստելլա"), L("رز", "روز", "Rose", "Ռոզա"),
            L("ایریس", "إيريس", "Iris", "Իրիս"), L("آمارا", "أمارا", "Amara", "Ամարա"),
            L("سلست", "سيليست", "Celeste", "Սելեստ"), L("اورورا", "أورورا", "Aurora", "Աուրորա"),
        ],
        "desc": L(
            "طراحی جاودان، ساخته‌شده با دقت برای ارزشمندترین لحظه‌های شما.",
            "تصميم خالد، صُنع بعناية لأغلى لحظاتك.",
            "Timeless design, crafted with care for your most precious moments.",
            "Անժամանակ դիզայն, պատրաստված հոգատարությամբ ձեր ամենաթանկ պահերի համար։",
        ),
    },
}

# Review sentences per language, by tone. Real sentences (not lorem ipsum) so the demo looks clean.
REVIEWS = {
    "pos": L(
        ["کیفیت عالی بود و دقیقاً مثل عکس بود.", "بسته‌بندی شیک و ارسال سریع، ممنون.", "طراحی ظریف و دلنشین، همسرم خیلی خوشش آمد.", "ارزش خرید داشت، حتماً دوباره خرید می‌کنم."],
        ["جودة ممتازة والقطعة مطابقة تماماً للصورة.", "تغليف أنيق وشحن سريع، شكراً لكم.", "تصميم رقيق وجميل، أعجب زوجتي كثيراً.", "تستحق الشراء، سأطلب مرة أخرى بالتأكيد."],
        ["Great quality, exactly like the photos.", "Elegant packaging and fast shipping, thank you.", "A delicate, beautiful design. My wife loved it.", "Worth every penny, I will order again."],
        ["Հիանալի որակ, ճիշտ ինչպես լուսանկարում։", "Նրբագեղ փաթեթավորում և արագ առաքում, շնորհակալություն։", "Նուրբ և գեղեցիկ դիզայն, կինս շատ հավանեց։", "Արժե գնել, անպայման նորից կպատվիրեմ։"],
    ),
    "mid": L(
        ["خوب است ولی انتظار داشتم کمی سبک‌تر باشد.", "کیفیت قابل قبول است، ولی ارسال کمی دیر رسید."],
        ["جيدة، لكنني توقعتها أخف قليلاً.", "جودة مقبولة، لكن الشحن تأخر قليلاً."],
        ["Nice piece, though I expected it to be a little lighter.", "Good quality, but delivery was a bit slow."],
        ["Լավ զարդ է, բայց սպասում էի, որ մի քիչ թեթև լինի։", "Որակը լավ է, բայց առաքումը մի փոքր ուշացավ։"],
    ),
    "neg": L(
        ["رنگ با عکس کمی فرق داشت.", "سایز مناسب نبود و تعویضش طول کشید."],
        ["اللون يختلف قليلاً عن الصورة.", "المقاس لم يكن مناسباً واستغرق الاستبدال وقتاً."],
        ["The color was slightly different from the photos.", "The size was off and the exchange took a while."],
        ["Գույնը լուսանկարից մի փոքր տարբերվում էր։", "Չափսը չհամապատասխանեց, փոխանակումը երկար տևեց։"],
    ),
}

CITIES = {
    "fa": ["تهران", "اصفهان", "شیراز", "مشهد", "تبریز", "کرج", "رشت", "یزد"],
    "ar": ["دبي", "الرياض", "جدة", "أبوظبي", "الكويت", "الدوحة", "عمّان", "المنامة"],
    "en": ["London", "New York", "Toronto", "Berlin", "Dubai", "Sydney", "Paris", "Amsterdam"],
    "hy": ["Երևան", "Գյումրի", "Վանաձոր", "Վաղարշապատ", "Աբովյան", "Հրազդան", "Կապան", "Գավառ"],
}

PHONE = {"fa": "+98 9## ### ####", "ar": "+971 5# ### ####", "en": "+1 ### ### ####", "hy": "+374 ## ### ###"}
