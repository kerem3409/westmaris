"""Switch SITE_ORIGIN and INDEXABLE only after final domain and public launch are confirmed."""
import json
from html import escape
SITE_ORIGIN='https://inturkey-transfer.yakaza6.chatgpt.site'
INDEXABLE=False

def page_url(path):
    p=path.strip('/')
    return SITE_ORIGIN+('/'+p+'/' if p else '/')

def alternate_path(path, lang):
    clean=path.strip('/')
    if clean=='en': clean=''
    elif clean.startswith('en/'): clean=clean[3:]
    if lang=='en': return 'en/'+clean if clean else 'en'
    return clean

def seo_meta(path,title,description,lang):
    url=page_url(path)
    tr=page_url(alternate_path(path,'tr')); en=page_url(alternate_path(path,'en'))
    # Preview remains private and nonindexable; no automatic switch based on hostname.
    tags=[
        f'<link rel="canonical" href="{url}">',
        f'<link rel="alternate" hreflang="tr" href="{tr}">',
        f'<link rel="alternate" hreflang="en" href="{en}">',
        f'<link rel="alternate" hreflang="x-default" href="{tr}">',
        '<meta name="robots" content="index, follow">' if INDEXABLE else '<meta name="robots" content="noindex, nofollow">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Westmaris Transfer">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:locale" content="{"tr_TR" if lang=="tr" else "en_US"}">',
        f'<meta property="og:image" content="{SITE_ORIGIN}/assets/slide-airport.webp">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{escape(title,quote=True)}">',
        f'<meta name="twitter:description" content="{escape(description,quote=True)}">',
        f'<meta name="twitter:image" content="{SITE_ORIGIN}/assets/slide-airport.webp">'
    ]
    org={'@type':'Organization','@id':SITE_ORIGIN+'/#organization','name':'Westmaris Transfer','url':SITE_ORIGIN+'/',
         'description':'Private airport transfers and chauffeur-driven vehicle hire in the Marmara and Aegean regions.',
         'address':{'@type':'PostalAddress','streetAddress':'Ortaklar, 1424. Sokak No.: 38 D','postalCode':'09330','addressLocality':'Germencik','addressRegion':'Aydın','addressCountry':'TR'}}
    website={'@type':'WebSite','@id':SITE_ORIGIN+'/#website','name':'Westmaris Transfer','url':SITE_ORIGIN+'/','publisher':{'@id':org['@id']},'inLanguage':['tr','en']}
    webpage={'@type':'WebPage','@id':url+'#webpage','url':url,'name':title,'description':description,'inLanguage':lang,'isPartOf':{'@id':website['@id']},'publisher':{'@id':org['@id']}}
    graph=[org,website,webpage]
    if path.strip('/') not in ('','en'):
        name=title.split(' | ')[0]
        slug=path.strip('/').split('/')[-1]
        marmara={'istanbul','istanbul-havalimani','sabiha-gokcen','uludag-ozel-arac','sapanca-ozel-arac','canakkale-ozel-arac'}
        region_names=['Marmara Bölgesi','Ege Bölgesi'] if '/hizmetler/' in '/'+path else ['Marmara Bölgesi' if slug in marmara else 'Ege Bölgesi']
        service={'@type':'Service','@id':url+'#service','name':name,'description':description,'serviceType':name,'provider':{'@id':org['@id']},'url':url,
                 'areaServed':[{'@type':'Place','name':region} for region in region_names]}
        breadcrumb={'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Ana Sayfa' if lang=='tr' else 'Home','item':page_url('' if lang=='tr' else 'en')},{'@type':'ListItem','position':2,'name':name,'item':url}]}
        webpage['breadcrumb']={'@id':breadcrumb['@id']}
        webpage['mainEntity']={'@id':service['@id']}
        graph.extend([service,breadcrumb])
    return ''.join(tags)+'<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<','\\u003c')+'</script>'

def write_index_files(dest,paths):
    locations=''.join('<url><loc>'+escape(page_url(p))+'</loc></url>' for p in sorted(paths))
    (dest/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+locations+'</urlset>\n',encoding='utf-8')
    (dest/'robots.txt').write_text('User-agent: *\n'+('Allow: /\nSitemap: '+SITE_ORIGIN+'/sitemap.xml\n' if INDEXABLE else 'Disallow: /\n'),encoding='utf-8')
