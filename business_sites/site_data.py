"""Mutaxassis portfolio: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'portfolio',
 'title': 'Mutaxassis portfolio',
 'category': 'Dizayner va fotograf',
 'color': '#2b2bff',
 'hero': 'Brendingiz odamlar eslab qoladigan ko‘rinishga ega bo‘lsin',
 'description': 'Logotip va brend ko‘rinishi, veb-sayt dizayni, mahsulot va portret suratlari. Kichik bizneslar bilan ishlayman, loyiha boshidan '
                'oxirigacha bitta odam bilan.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Javob 24 soat ichida, dushanba–juma',
 'fonts': 'family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Xizmatlar',
            'cta': 'Loyiha muhokamasi',
            'item': 'So‘rash',
            'contact': 'Loyihangiz haqida yozing',
            'contact_text': 'Nima kerakligini, budjet va muddatni yozing. 24 soat ichida javob beraman va qisqa qo‘ng‘iroq belgilaymiz.',
            'catalog_text': 'Narxlar boshlang‘ich. Aniq smeta qisqa suhbatdan keyin yoziladi.',
            'details': 'Loyiha',
            'submit': 'Yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Keyingi loyiha sizniki bo‘lishi mumkin',
            'visit_text': 'Oyiga 3 tadan ortiq loyiha olmayman, shuning uchun oldindan yozing.',
            'search': 'Brending, sayt, surat...',
            'note': ''},
 'items': [('Brend ko‘rinishi', 'Logotip, ranglar, shriftlar va qisqa brendbuk.', '4 000 000 so‘mdan', 'Dizayn', '3–4 hafta'),
           ('Veb-sayt dizayni', '5 sahifagacha, mobil versiya bilan.', '6 000 000 so‘mdan', 'Dizayn', '4–6 hafta'),
           ('Menyu va bosma materiallar', 'Menyu, vizitka, flayer.', '1 500 000 so‘mdan', 'Dizayn', '1–2 hafta'),
           ('Mahsulot suratlari', 'Oq fonda va hayotiy kompozitsiyada.', '150 000 so‘m / surat', 'Fotosurat', '10 suratdan'),
           ('Portret sessiyasi', 'Studiyada yoki ochiq havoda, 20 ta ishlangan surat.', '1 200 000 so‘m', 'Fotosurat', '1 soat')],
 'faq': [('Qancha vaqt oladi?', 'Brend ko‘rinishi 3–4 hafta, sayt dizayni 4–6 hafta. Har bir bosqich oxirida natijani ko‘rib, izoh berasiz.'),
         ('Nechta tuzatish kiradi?', 'Har bir bosqichda ikki marta tuzatish narxga kiradi.'),
         ('Saytni dasturlab ham berasizmi?', 'Dizayndan tashqari, sheriklarim bilan saytni ishga tushirib ham beraman.')]}
