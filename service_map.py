from html import escape
from urllib.parse import urlencode
# Geographic schematic using approximate location coordinates.
POINTS=[
('ist','IST','İstanbul Havalimanı','Istanbul Airport',28.752,41.275,'airport','marmara',-16,-17,'end','istanbul-havalimani'),
('saw','SAW','Sabiha Gökçen Havalimanı','Sabiha Gökçen Airport',29.309,40.899,'airport','marmara',17,-10,'start','sabiha-gokcen'),
('istanbul','İstanbul','İstanbul','Istanbul',28.978,41.008,'city','marmara',-17,15,'end',''),
('bursa','Bursa','Bursa','Bursa',29.060,40.188,'city','marmara',-15,-14,'end',''),
('uludag','Uludağ','Uludağ','Uludağ',29.135,40.105,'city','marmara',17,22,'start','uludag-ozel-arac'),
('sapanca','Sapanca','Sapanca','Sapanca',30.267,40.691,'city','marmara',0,25,'middle','sapanca-ozel-arac'),
('canakkale','Çanakkale','Çanakkale','Çanakkale',26.414,40.146,'city','marmara',12,-16,'start','canakkale-ozel-arac'),
('assos','Assos','Assos','Assos',26.336,39.490,'hire','ege',-15,-15,'end','assos-ozel-arac'),
('kazdaglari','Kazdağları','Kazdağları','Kaz Mountains',26.853,39.701,'hire','ege',13,-12,'start','kazdaglari-ozel-arac'),
('ayvalik','Ayvalık','Ayvalık / Cunda','Ayvalık / Cunda',26.693,39.319,'city','ege',-14,14,'end','ayvalik-cunda-ozel-arac'),
('bergama','Bergama','Bergama','Bergama',27.182,39.121,'hire','ege',14,5,'start','bergama-ozel-arac'),
('adb','ADB','İzmir Adnan Menderes Havalimanı','Izmir Adnan Menderes Airport',27.157,38.292,'airport','ege',19,-10,'start','izmir-havalimani-transferi'),
('izmir','İzmir','İzmir','Izmir',27.142,38.423,'city','ege',-15,-17,'end',''),
('kusadasi','Kuşadası','Kuşadası','Kuşadası',27.257,37.859,'city','ege',-16,23,'end','izmir-havalimani-kusadasi'),
('efes','Efes','Efes','Ephesus',27.341,37.941,'hire','ege',19,0,'start','efes-ozel-arac'),
('aydin','Aydın','Aydın','Aydın',27.842,37.845,'city','ege',10,20,'start',''),
('cesme','Çeşme','Çeşme','Çeşme',26.307,38.324,'city','ege',-12,-10,'end','izmir-havalimani-cesme'),
('didim','Didim','Didim','Didim',27.267,37.376,'city','ege',-13,9,'end','izmir-havalimani-didim'),
('pamukkale','Pamukkale','Pamukkale','Pamukkale',29.116,37.923,'hire','ege',-14,-19,'end','pamukkale-ozel-arac'),
('dnz','DNZ','Denizli Çardak Havalimanı','Denizli Çardak Airport',29.701,37.785,'airport','ege',16,4,'start','denizli-havalimani-transferi'),
('bjv','BJV','Milas–Bodrum Havalimanı','Milas–Bodrum Airport',27.664,37.250,'airport','ege',15,-13,'start','bodrum-havalimani-transferi'),
('bodrum','Bodrum','Bodrum','Bodrum',27.430,37.035,'city','ege',-14,18,'end',''),
('marmaris','Marmaris','Marmaris','Marmaris',28.273,36.852,'city','ege',-15,18,'end',''),
('dlm','DLM','Dalaman Havalimanı','Dalaman Airport',28.793,36.713,'airport','ege',14,-19,'start','dalaman-havalimani-transferi'),
('fethiye','Fethiye','Fethiye','Fethiye',29.116,36.622,'city','ege',17,16,'start',''),
]
def xy(lon,lat): return (round(52+(lon-25.5)*125,1),round(48+(41.65-lat)*122,1))
def path(coords,close=True):
    return 'M'+' L'.join(f'{x},{y}' for x,y in (xy(*v) for v in coords))+(' Z' if close else '')
def render_map(en):
    h='/en/' if en else '/'
    def t(tr,eng):return eng if en else tr
    land=[(25.8,41.65),(30.95,41.65),(30.95,36.3),(29.65,36.33),(29.36,36.65),(28.95,36.64),(28.75,36.77),(28.44,36.82),(28.30,36.74),(27.97,36.68),(28.10,36.87),(28.28,36.98),(27.64,36.88),(27.35,37.02),(27.54,37.10),(27.44,37.29),(27.19,37.36),(27.24,37.58),(27.07,37.68),(27.29,37.89),(27.19,38.03),(26.60,38.12),(26.25,38.29),(26.50,38.43),(26.80,38.40),(27.05,38.39),(26.80,38.53),(26.71,38.76),(26.91,38.88),(26.85,39.11),(26.69,39.30),(26.21,39.48),(26.08,39.65),(26.22,39.87),(26.33,40.05),(26.45,40.19),(26.68,40.41),(27.06,40.36),(27.52,40.34),(27.71,40.47),(28.0,40.38),(28.48,40.39),(28.72,40.47),(29.12,40.63),(29.38,40.68),(29.71,40.73),(29.51,40.80),(29.19,40.76),(29.03,40.98),(29.12,41.17),(29.20,41.28),(28.86,41.24),(28.53,41.36),(28.24,41.37),(27.93,41.53),(27.70,41.65)]
    thrace=[(25.8,41.65),(27.70,41.65),(28.24,41.37),(28.86,41.24),(29.13,41.22),(29.03,41.11),(28.97,41.03),(28.69,40.98),(28.34,41.04),(28.02,40.99),(27.66,40.95),(27.24,40.68),(26.91,40.61),(26.68,40.46),(26.39,40.25),(26.18,40.10),(26.17,40.32),(26.40,40.58),(26.1,40.78),(25.8,40.9)]
    # Continental outline: mainland is drawn separately from Thrace.
    mainland=[(30.95,41.12)]+land[2:land.index((29.20,41.28))+1]
    mainland=mainland[:mainland.index((29.20,41.28))+1]+[(29.56,41.16),(30.1,41.14),(30.95,41.12)]
    islands=[[(26.18,39.35),(26.57,39.34),(26.62,39.16),(26.39,39.0),(26.12,39.13)],[(26.00,38.62),(26.17,38.55),(26.15,38.3),(26.02,38.15),(25.94,38.41)],[(26.63,37.8),(27.04,37.75),(26.99,37.65),(26.69,37.67)],[(27.05,36.97),(27.28,36.93),(27.10,36.77),(26.91,36.8)]]
    base=f'<path class="map-land" d="{path(mainland)}"/><path class="map-land" d="{path(thrace)}"/>'+''.join(f'<path class="map-island" d="{path(i)}"/>' for i in islands)
    # Subtle regional division; no implied road or scheduled service.
    base+=f'<path class="map-boundary" d="{path([(26.65,39.6),(27.4,39.66),(28.1,39.45),(29,39.65),(30.95,39.6)],False)}"/>'
    pos={p[0]:xy(p[4],p[5]) for p in POINTS}
    connections=[('ist','istanbul'),('saw','istanbul'),('bursa','uludag'),('saw','sapanca'),('ayvalik','assos'),('ayvalik','kazdaglari'),('ayvalik','bergama'),('adb','izmir'),('adb','kusadasi'),('adb','efes'),('adb','cesme'),('adb','didim'),('adb','aydin'),('dnz','pamukkale'),('bjv','bodrum'),('dlm','fethiye'),('dlm','marmaris')]
    lines=''
    for i,(a,b) in enumerate(connections):
        x,y=pos[a];u,v=pos[b]
        d=f'M{x},{y} Q{(x+u)/2+(-1 if i%2 else 1)*22},{(y+v)/2} {u},{v}'
        lines+=f'<g class="map-connection" data-region="{next(p[7] for p in POINTS if p[0]==a)}" data-start="{a}" data-end="{b}"><path class="map-route-base" d="{d}"/><path class="map-route-flow" d="{d}" pathLength="100" style="animation-delay:{-i*.56}s"/></g>'
    markers=''; options={'marmara':[], 'ege':[]}; details=''
    for i,(key,code,tr,name,lon,lat,kind,region,dx,dy,anchor,slug) in enumerate(POINTS):
        name=t(tr,name); label=t(code,'Istanbul' if key=='istanbul' else 'Izmir' if key=='izmir' else 'Ephesus' if key=='efes' else code); x,y=pos[key]
        cls='map-marker '+kind+(' selected' if i==0 else '')
        markers+=f'<g class="{cls}" data-map-point="{key}" data-region="{region}" role="button" tabindex="0" aria-label="{escape(name)}" aria-pressed="{str(i==0).lower()}" transform="translate({x} {y})"><circle class="map-hit" r="{9 if key in ("bursa","uludag") else 17}"/><circle class="map-halo" r="12"/><circle class="map-selection-ring" r="17"/><circle class="map-core" r="{6 if kind=="airport" else 4}"/><text x="{dx}" y="{dy}" text-anchor="{anchor}">{escape(label)}</text></g>'
        option_name=f'{name} ({code})' if kind=='airport' else name
        options[region].append(f'<option value="{key}" {"selected" if i==0 else ""}>{escape(option_name)}</option>')
        desc=t('Havalimanı karşılama ve özel transfer için güzergâhınızı paylaşın.','Share your route for private airport pickup and transfer.') if kind=='airport' else t('Gezi programınıza uygun şoförlü özel araç talep edin.','Request a chauffeur-driven vehicle for your sightseeing itinerary.') if kind=='hire' else t('Otel, adres veya organizasyonunuz için ulaşım talebinizi oluşturun.','Request transport for your hotel, address or event.')
        query={'service':'chauffeur','to':name} if slug.endswith('-ozel-arac') and key not in ('efes','pamukkale') else {'mode':'hire','to':name} if kind=='hire' else {'mode':'transfer','from':name}
        link=h+'?'+urlencode(query)+'#talep'
        detail=f'<a class="map-more" href="{h}destinasyon/{slug}/">{t("Detayları incele","View details")}</a>' if slug else ''
        details+=f'<div class="map-detail" data-map-detail="{key}" {"hidden" if i else ""}><div class="map-type">{t("Havalimanı","Airport") if kind=="airport" else t("Özel araç tahsisi","Private vehicle hire") if kind=="hire" else t("Destinasyon","Destination")}</div><h3>{escape(name)}</h3><p>{desc}</p><a class="btn map-request" href="{escape(link,quote=True)}">{t("Araç talep et","Request a vehicle")}</a>{detail}</div>'
    option_groups=''.join(f'<optgroup label="{t("Marmara Bölgesi","Marmara Region") if region=="marmara" else t("Ege Bölgesi","Aegean Region")}" data-region="{region}">{"".join(values)}</optgroup>' for region,values in options.items())
    return f'''<div class="coverage-map" data-coverage-map>
    <div class="map-toolbar"><div class="map-filters" aria-label="{t('Bölge seçin','Select region')}"><button type="button" data-map-filter="all" aria-pressed="true">{t('Tüm bölgeler','All regions')}</button><button type="button" data-map-filter="marmara" aria-pressed="false">Marmara</button><button type="button" data-map-filter="ege" aria-pressed="false">{t('Ege','Aegean')}</button></div><button class="map-pause" type="button" aria-pressed="false">{t('Hareketi duraklat','Pause movement')}</button></div>
    <div class="map-layout"><div class="map-visual"><svg viewBox="0 0 760 720" xmlns="http://www.w3.org/2000/svg" aria-label="{t('Marmara ve Ege hizmet noktaları, şematik harita','Schematic map of Marmara and Aegean service locations')}"><defs><pattern id="map-grid" width="38" height="38" patternUnits="userSpaceOnUse"><path d="M38 0H0V38" fill="none" stroke="#89adc4" stroke-opacity=".07"/></pattern></defs><rect width="760" height="720" fill="url(#map-grid)"/>{base}<g class="map-labels" aria-hidden="true"><text x="250" y="185">{t('MARMARA DENİZİ','SEA OF MARMARA')}</text><text x="33" y="390" transform="rotate(-90 33 390)">{t('EGE DENİZİ','AEGEAN SEA')}</text><text x="610" y="250">MARMARA</text><text x="545" y="390">{t('EGE','AEGEAN')}</text></g>{lines}{markers}</svg><div class="map-legend"><span><i class="point-dot airport"></i>{t('Havalimanı','Airport')}</span><span><i class="point-dot city"></i>{t('Destinasyon','Destination')}</span><span><i class="point-dot hire"></i>{t('Özel araç','Private hire')}</span></div></div>
    <aside class="map-side"><div class="map-select-field"><label for="map-location">{t('Hizmet noktası seçin','Select a service location')}</label><select id="map-location" class="map-location" aria-describedby="map-select-hint">{option_groups}</select><p id="map-select-hint" class="map-instruction">{t('Haritaya dokunarak da konum seçebilirsiniz.','You can also select a location on the map.')}</p></div><div class="map-details" aria-live="polite">{details}</div><p class="map-note">{t('Bağlantılar temsilîdir, navigasyon veya canlı araç konumu değildir. Hizmet müsaitliği teklif sırasında teyit edilir.','Connections are illustrative, not navigation or live vehicle positions. Availability is confirmed with your quote.')}</p></aside></div></div>'''
