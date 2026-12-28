"""Customer-facing service facts and FAQs; unconfirmed commercial terms stay out."""
from html import escape

def fleet(en):
    data=[
        ('Mercedes Vito / VIP Vito','1–5 yolcu','1–5 passengers','Aileler, çiftler ve küçük gruplar için şoförlü Vito veya VIP Vito seçenekleri. Bagaj miktarına göre araç düzeni teyit edilir.','Chauffeured Vito or VIP Vito options for couples, families and small groups. Seating and luggage space are confirmed for your trip.','service-1.jpg'),
        ('Mercedes Sprinter','6–10 yolcu','6–10 passengers','Kalabalık aileler, iş grupları ve özel gezi programları için Sprinter seçeneği. Bagaj ve ekipman ihtiyaçlarını belirtin.','A Sprinter option for larger families, business groups and private excursions. Tell us about luggage and equipment.','slide-group.webp'),
        ('Grup araçları' if not en else 'Group transport','11+ yolcu','11+ passengers','Daha büyük kapasiteli minibüs veya birden fazla araç için özel talep oluşturun. Araç tipi, ruhsatlı yolcu kapasitesi ve müsaitlik teyit edilir.','Request a larger minibus or multiple vehicles for bigger groups. Vehicle type, approved passenger capacity and availability are confirmed before booking.','service-4.jpg')
    ]
    return '<div class="fleet">'+''.join(f'<article class="reveal"><img src="/assets/{img}" loading="lazy" alt="{escape(name)} — {"illustrative image" if en else "temsili görsel"}"><h3>{escape(name)}</h3><p class="capacity">{enp if en else trp}</p><p>{ent if en else trt}</p></article>' for name,trp,enp,trt,ent,img in data)+'</div><p class="vehicle-note">'+('Passenger counts exclude the driver. Final seating and luggage capacity depend on the specific vehicle; all options are subject to availability.' if en else 'Yolcu sayıları şoför hariçtir. Kesin koltuk ve bagaj kapasitesi araç modeline göre değişir; seçenekler müsaitliğe bağlıdır.')+'</p>'

def questions(en, kind='home', slug=''):
    common=[
      ('Fiyatı nasıl öğrenebilirim?','Güzergâh, tarih, yolcu ve bagaj sayısını paylaşarak Westmaris Transfer’dan özel fiyat teklifi isteyin. Fiyat, ödeme şekli ve dahil olan hizmetler teklif aşamasında netleştirilir.','How do I get a price?','Request a personalised quote from Westmaris Transfer with your route, date, passengers and luggage. Price, payment method and inclusions are specified in the quote.'),
      ('Kaç kişilik araç seçenekleri var?','1–5 yolcu için Vito veya VIP Vito, 6–10 yolcu için Sprinter öneriyoruz. 11 ve üzeri yolcu için daha büyük minibüs veya birden fazla araç seçeneği müsaitliğe göre değerlendirilir.','What passenger capacities are available?','We suggest a Vito or VIP Vito for 1–5 passengers and a Sprinter for 6–10. For 11 or more, a larger minibus or multiple vehicles can be considered subject to availability.'),
      ('Araç talebi rezervasyon anlamına gelir mi?','Hayır. Talebinizi oluşturmak rezervasyonu kesinleştirmez. Araç uygunluğu, fiyat ve koşullar yazılı olarak karşılıklı teyit edildikten sonra rezervasyon kesinleşir.','Does a request confirm my booking?','No. A request does not confirm a reservation. Availability, price and conditions must be agreed in writing before a booking is confirmed.'),
      ('Çocuk koltuğu veya ilave bagaj için ne yapmalıyım?','Çocukların yaşını, koltuk ihtiyacını, valiz ve varsa büyük ekipman sayısını talebinizde belirtin. Uygun donanım ve olası ek ücret teklif sırasında teyit edilir.','What if I need child seats or extra luggage space?','Specify children’s ages, seat requirements, suitcase count and any bulky equipment. Suitable equipment and any extra cost are confirmed with the quote.'),
      ('Rezervasyonumu değiştirebilir veya iptal edebilir miyim?','Değişiklik, iptal ve iade koşulları seçilen hizmet ve rezervasyona göre değişebilir. Kesin koşulları ödeme veya rezervasyon onayından önce yazılı olarak isteyin.','Can I change or cancel a booking?','Changes, cancellation and refunds can depend on the service and reservation. Request the exact written conditions before payment or booking confirmation.')
    ]
    airport=[
      ('Havalimanında nasıl karşılanacağım?','Uçuş numaranızı ve geliş saatinizi paylaşın. Karşılama noktası ve sürücü ile iletişim bilgileri rezervasyon teyidinde belirlenir.','How will I meet my driver at the airport?','Share your flight number and arrival time. The meeting point and driver contact details are agreed at booking confirmation.'),
      ('Uçağım gecikirse ne olur?','Gecikme halinde iletişim kurun. Uçuş bilgisi üzerinden yeni alış saati ve araç müsaitliği değerlendirilir; bekleme süresi ve varsa ek ücret rezervasyon koşullarında netleştirilir.','What if my flight is delayed?','Contact us if your flight is delayed. Pickup time and availability can be reassessed using your flight information; waiting limits and any charges are agreed in the reservation terms.'),
      ('Gidiş-dönüş transferi talep edebilir miyim?','Evet, iki yolculuğun tarih, saat ve adresini paylaşarak gidiş-dönüş için teklif isteyebilirsiniz.','Can I request a round-trip transfer?','Yes. Share the dates, times and addresses for both journeys to request a round-trip quote.'),
      ('Transfer ne kadar sürer?','Süre, kesin alış ve varış adresi, trafik ve yol koşullarına göre değişir. Uçuş saatinize uygun tahmini yolculuk süresini talebiniz sırasında öğrenebilirsiniz.','How long does a transfer take?','Timing depends on the exact addresses, traffic and road conditions. Request an estimated journey time when arranging your trip.')
    ]
    hire=[
      ('Saatlik veya günlük şoförlü araç talep edebilir miyim?','Evet. Alış adresini, durakları, tahmini kullanım süresini ve kişi sayısını paylaşarak saatlik, günlük veya çok günlük araç teklifi isteyin.','Can I request a vehicle by the hour or day?','Yes. Share your pickup address, stops, expected duration and group size for an hourly, daily or multi-day vehicle quote.'),
      ('Efes ve Pamukkale için tur paketi mi satıyorsunuz?','Westmaris’ın odağı özel ulaşım ve gezi programlarına şoförlü araç tahsisidir. Rehber, giriş biletleri veya tur paketi fiyata dahil varsayılmaz.','Do you sell Ephesus and Pamukkale tour packages?','Westmaris focuses on private transport and chauffeured vehicle hire for sightseeing itineraries. Guides, admission tickets and tour packages are not assumed to be included.'),
    ]
    events=[
      ('Düğün, kongre veya tur organizasyonuna araç ayarlanabilir mi?','Etkinlik tarihi, noktaları, yolcu sayısı ve zaman planını paylaşarak Vito, Sprinter veya daha büyük grup araçları için teklif isteyin. Süsleme ve özel talepler ayrıca teyit edilir.','Can I request a vehicle for a wedding, conference or organised tour?','Share the date, event locations, group size and schedule to request a Vito, Sprinter or larger group transport. Decoration and special requests are confirmed separately.')
    ]
    rows=common+ (airport+hire+events if kind=='home' else (hire+events if kind=='hire' else airport))
    if slug=='vip-transfer':
        rows += [('VIP transfer ile standart transfer arasındaki fark nedir?','VIP seçenekte konfor ve iç donanım beklentilerinizi belirtebilirsiniz. Kesin donanım ve araç modeli teklifte teyit edilir.','What is the difference between VIP and standard transfers?','Specify your comfort and interior preferences for VIP transport. The exact equipment and vehicle model are confirmed in the quote.')]
    return [(r[2],r[3]) if en else (r[0],r[1]) for r in rows]

def faq(en, kind='home', slug=''):
    return '<section class="section"><div class="wrap faq"><h2>'+('Frequently asked questions' if en else 'Sık sorulan sorular')+'</h2>'+''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in questions(en,kind,slug))+'</div></section>'

def company(en, address, phone, uri):
    title='About Westmaris Transfer' if en else 'Westmaris Transfer hakkında'
    intro='Westmaris Transfer coordinates private airport transfers, VIP transport and chauffeur-driven vehicle requests across the Marmara and Aegean regions, with a contact address in Germencik, Aydın. Services are arranged subject to vehicle availability.' if en else 'Westmaris Transfer, Aydın Germencik’teki iletişim adresi üzerinden Marmara ve Ege bölgelerinde havalimanı transferi, VIP ulaşım ve şoförlü araç taleplerini organize eder. Hizmetler araç müsaitliğine göre planlanır.'
    areas='Marmara: İstanbul, İstanbul Havalimanı (IST), Sabiha Gökçen (SAW), Bursa–Uludağ, Sapanca, Çanakkale ve çevresi. Ege: İzmir (ADB), Kuşadası, Aydın, Denizli (DNZ), Muğla, Bodrum (BJV), Dalaman (DLM), Efes ve Pamukkale çevresi.' if not en else 'Marmara: Istanbul, Istanbul Airport (IST), Sabiha Gökçen (SAW), Bursa–Uludağ, Sapanca, Çanakkale and nearby areas. Aegean: Izmir (ADB), Kuşadası, Aydın, Denizli (DNZ), Muğla, Bodrum (BJV), Dalaman (DLM), Ephesus and Pamukkale.'
    pending='Legal company name and authorised agency details will be confirmed before public launch.' if en else 'Resmî şirket unvanı ve yetkili acente bilgileri, halka açık yayın öncesinde doğrulanacaktır.'
    return f'<section class="section alt" id="hakkimizda"><div class="wrap company-section"><div><h2>{title}</h2><p>{intro}</p><h3>{"Service areas" if en else "Hizmet alanları"}</h3><p>{areas}</p></div><div class="company-contact"><h3>{"Business and contact details" if en else "İşletme ve iletişim bilgileri"}</h3><dl><dt>{"Brand" if en else "Marka"}</dt><dd>Westmaris Transfer</dd><dt>{"Contact address" if en else "İletişim adresi"}</dt><dd>{escape(address)}</dd><dt>{"Phone" if en else "Telefon"}</dt><dd><a href="tel:{uri}">{phone}</a></dd></dl><p class="company-note">{pending}</p></div></div></section>'

def transfer_facts(en, kind, origin, destination, slug):
    rows=[
       ('Araç seçimi','Vehicle selection','1–5 yolcu: Vito / VIP Vito; 6–10: Sprinter; 11+: özel grup teklifi.','1–5: Vito / VIP Vito; 6–10: Sprinter; 11+: group quote.'),
       ('Bagaj','Luggage','Valiz ve ekipman sayısını belirtin; bagaj kapasitesi araçla birlikte teyit edilir.','Specify suitcases and equipment; luggage capacity is confirmed with the vehicle.'),
       ('Süre','Duration','Güzergâh ve adres bilgilerine göre tahmini süre teklif aşamasında belirlenir.','Estimated travel or hire time is based on the itinerary and addresses.'),
       ('Fiyat','Price','Yolculuğunuza özel fiyat teklifi isteyin.','Request a personalised quote.')]
    times={
      'izmir-havalimani-kusadasi':('Yaklaşık 60–90 dakika (Kuşadası merkez).','About 60–90 minutes (central Kuşadası).','https://www.travelmath.com/driving-time/from/ADB/to/Kusadasi%2C%2BTurkey'),
      'izmir-havalimani-didim':('Yaklaşık 1 saat 40 dakika – 2 saat (Didim merkez).','About 1 hour 40 minutes – 2 hours (central Didim).','https://www.rome2rio.com/s/Izmir-Airport-ADB/Didim'),
      'izmir-havalimani-cesme':('Yaklaşık 60–90 dakika (Çeşme merkez).','About 60–90 minutes (central Çeşme).','https://www.rome2rio.com/s/Izmir-Airport-ADB/%C3%87e%C5%9Fme')
    }
    source=''
    if slug in times:
        tr_time,en_time,url=times[slug]
        rows[2]=('Tahmini yolculuk süresi','Estimated journey time',tr_time+' Trafik ve kesin adrese göre değişir.',en_time+' Varies with traffic and the exact address.')
        source=f'<p class="vehicle-note"><a href="{url}" target="_blank" rel="noopener noreferrer">{"Journey time reference" if en else "Yolculuk süresi kaynağı"}</a> · {"Approximate planning estimate, not a guaranteed arrival time." if en else "Planlama amaçlı tahmindir; kesin varış taahhüdü değildir."}</p>'
    if origin: rows.insert(0,('Alış noktası','Pickup point',origin,origin))
    if destination: rows.insert(1 if origin else 0,('Varış noktası','Destination',destination,destination))
    if kind=='transfer': rows.insert(-1,('Havalimanı karşılama','Airport pickup','Uçuş numarası, geliş saati ve buluşma noktası rezervasyon öncesinde netleştirilir.','Flight number, arrival time and meeting point are agreed before booking.'))
    return '<section class="section alt journey-info"><div class="wrap"><h2>'+('Journey and vehicle details' if en else 'Yolculuk ve araç bilgileri')+'</h2><dl class="journey-grid">'+''.join(f'<div><dt>{escape(b if en else a)}</dt><dd>{escape(d if en else c)}</dd></div>' for a,b,c,d in rows)+'</dl>'+source+'</div></section>'
