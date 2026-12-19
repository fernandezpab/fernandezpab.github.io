from pathlib import Path
from html import escape
from posixpath import relpath
import json
ROOT=Path(__file__).resolve().parent.parent
LANGS=('en','es')
routes={'home':{'en':'index.html','es':'es/index.html'},'research':{'en':'research/index.html','es':'es/research/index.html'},'publications':{'en':'publications/index.html','es':'publicaciones/index.html'},'teaching':{'en':'teaching/index.html','es':'es/teaching/index.html'},'cv':{'en':'cv/index.html','es':'es/cv/index.html'},'code':{'en':'data-code/index.html','es':'es/data-code/index.html'},'course':{'en':'clases-mercado/index.html','es':'clases-mercado/index.html'}}
labels={'en':{'home':'About','research':'Research','publications':'Publications','teaching':'Teaching','code':'Methods & Tools','cv':'CV'},'es':{'home':'Sobre mí','research':'Investigación','publications':'Publicaciones','teaching':'Docencia','code':'Métodos y herramientas','cv':'CV'}}
base='https://fernandezpab.github.io/'
email='mailto:pbfernandz@gmail.com'
papers=json.loads((ROOT/'_redesign/papers.json').read_text())
def tr(lang,en,es): return en if lang=='en' else es
def href(route,lang,current): return relpath(routes[route][lang],str(Path(current).parent))
def asset(path,current): return relpath(path,str(Path(current).parent))
def link(route,lang,current,label=None,cls=''): return f'<a class="{cls}" href="{href(route,lang,current)}">{label or labels[lang].get(route,route)}</a>'
def ext(url,label,cls=''): return f'<a class="{cls}" href="{escape(url,quote=True)}">{label}</a>'
def head(title,desc): return f'<header class="page-head"><div class="wrap"><h1>{title}</h1><p>{desc}</p></div></header>'
def action(url,label,secondary=False): return ext(url,label,'button secondary' if secondary else 'button')
def publications(lang,current,home=False,kind_filter=None):
    out='<div class="papers">'
    for p in papers:
        if kind_filter and p['kind'][0]!=kind_filter: continue
        kind=tr(lang,*p['kind'])
        out+=f'<article class="paper"><div><div class="kind">{kind}</div><div class="subtle">{p["year"]}</div></div><div><h3>{ext(p["link"],escape(p["title"]))}</h3><p>{escape(p["authors"])}</p><p><em>{escape(p["venue"])}</em></p><div class="paper-links">{ext(p["link"],tr(lang,"View paper ↗","Ver trabajo ↗"))}'
        if p.get('pdf'): out+=ext(p['pdf'],tr(lang,'Download PDF ↓','Descargar PDF ↓'))
        out+='</div>'
        if p.get('summary'): out+=f'<p class="paper-summary">{escape(tr(lang,*p["summary"]))}</p>'
        out+='</div></article>'
    return out+'</div>'
areas=[
(('Economics of Crime','Economía del crimen'),('Crime, public safety and criminal justice policy.','Crimen, seguridad ciudadana y políticas de justicia penal.')),
(('Impact Evaluation','Evaluación de impacto'),('Causal inference and empirical evaluation of public policies.','Inferencia causal y evaluación empírica de políticas públicas.')),
(('Public Finance & Development','Finanzas públicas y desarrollo'),('Fiscal incidence, education, labor markets and inequality in Latin America.','Incidencia fiscal, educación, mercados laborales y desigualdad en América Latina.')),
(('Applied Econometrics','Econometría aplicada'),('Quantitative methods, spatial analysis and reproducible research.','Métodos cuantitativos, análisis espacial e investigación reproducible.'))]
def interests(lang):
    return '<div class="areas">'+''.join(f'<article class="area"><h3>{tr(lang,*a)}</h3><p>{tr(lang,*b)}</p></article>' for a,b in areas)+'</div>'
def shell(lang,key,title,desc,body):
    current=routes[key][lang]; es=lang=='es'
    path=routes[key][lang].removesuffix('index.html'); alt='es' if lang=='en' else 'en'
    altpath=routes[key][alt].removesuffix('index.html')
    nav=''.join(f'<a href="{href(k,lang,current)}"'+(' aria-current="page"' if key==k else '')+f'>{v}</a>' for k,v in labels[lang].items())
    languages=''.join(f'<a lang="{l}" href="{href(key,l,current)}"'+(' aria-current="page"' if l==lang else '')+f' aria-label="{tr(l,"English","Español")}">{l.upper()}</a>' for l in LANGS) if key!='course' else link('teaching','es',current,'ES')
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | Pablo Fernández</title><meta name="description" content="{escape(desc,quote=True)}"><link rel="canonical" href="{base+path}"><meta property="og:title" content="{escape(title,quote=True)} | Pablo Fernández"><meta property="og:description" content="{escape(desc,quote=True)}"><link rel="alternate" hreflang="{lang}" href="{base+path}"><link rel="alternate" hreflang="{alt}" href="{base+altpath}"><link rel="stylesheet" href="{asset('assets/css/pablo.css',current)}"><script defer src="{asset('assets/js/grafito-reveal.js',current)}"></script></head>
<body><a class="skip" href="#main">{tr(lang,'Skip to content','Ir al contenido')}</a><header class="site-header"><div class="wrap top"><a class="brand" href="{href('home',lang,current)}" aria-label="Pablo Fernández">PF</a><nav class="nav" aria-label="{tr(lang,'Main navigation','Navegación principal')}">{nav}</nav><div class="language">{languages}</div></div></header>
<main id="main">{body}</main><footer class="footer"><div class="wrap"><span>© 2026 Pablo Fernández · Tucumán, Argentina</span><div>{ext(email,tr(lang,'Email','Correo'))}{link('cv',lang,current,'CV')}</div></div></footer></body></html>'''
def home(lang,c):
    role=tr(lang,'Economist · PhD candidate in Economics','Economista · Candidato doctoral en Economía')
    specialty=tr(lang,'Applied microeconomics, impact evaluation & public policy','Microeconomía aplicada, evaluación de impacto y políticas públicas')
    intro=tr(lang,'I’m an applied microeconomist studying crime, education and inequality in Latin America. I use econometrics and spatial data to evaluate public policies.','Investigo el crimen, la educación y la desigualdad en América Latina desde la microeconomía aplicada. Uso econometría y datos geoespaciales para evaluar políticas públicas.')
    bio=tr(lang,'I hold a Master’s degree in Economics from the University of San Andrés (UdeSA), where I am pursuing a PhD, and I am completing a Master’s in Econometrics at Universidad Torcuato Di Tella (UTDT). I graduated in Economics from the National University of Tucumán (UNT).','Soy magíster en Economía por la Universidad de San Andrés (UdeSA), donde curso el Doctorado, y estoy finalizando la Maestría en Econometría de la Universidad Torcuato Di Tella (UTDT). Soy economista egresado de la Universidad Nacional de Tucumán (UNT).')
    exp=tr(lang,'I have collaborated with the Inter-American Development Bank (IDB), CAF, CELIV and Universidad Torcuato Di Tella. My research spans labor markets, informality, crime and development.','He colaborado con el Banco Interamericano de Desarrollo (BID), CAF, CELIV y la Universidad Torcuato Di Tella. Mi investigación abarca mercados laborales, informalidad, crimen y desarrollo.')
    cv=asset(tr(lang,'files/cv.pdf','files/cv_esp.pdf'),c)
    return f'''<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><div class="eyebrow">{role}</div><h1>Pablo <em>Fernández</em></h1><p>{intro}</p><div class="actions">{action(cv,tr(lang,'Download CV ↓','Descargar CV ↓'))}{link('research',lang,c,tr(lang,'Explore my research →','Explorar mi investigación →'),'button secondary')}{ext(email,tr(lang,'Get in touch ↗','Contacto ↗'),'plain-link')}</div></div><div class="place">Tucumán, Argentina</div></div></section>
<section class="wrap section" id="about"><div class="intro-grid"><div><h2>{tr(lang,'About me','Sobre mí')}</h2><p>{bio}</p><p>{exp}</p></div><aside class="hero-profile"><div class="eyebrow">{tr(lang,'Academic background','Formación académica')}</div><div class="credential"><strong><a href="https://udesa.edu.ar/">UdeSA</a></strong><span>{tr(lang,'PhD in Economics (in progress) · Master’s in Economics','Doctorado en Economía (en curso) · Maestría en Economía')}</span></div><div class="credential"><strong><a href="https://www.utdt.edu/">UTDT</a></strong><span>{tr(lang,'MSc in Econometrics (in progress)','Maestría en Econometría (en curso)')}</span></div><div class="credential"><strong><a href="https://face.unt.edu.ar/web/">UNT</a></strong><span>{tr(lang,'Economics degree','Licenciatura en Economía')}</span></div><p class="location">Tucumán, Argentina</p></aside></div></section>
<section class="wrap section fields"><div><div><h2>{tr(lang,'Research interests','Intereses de investigación')}</h2>{interests(lang)}</div></div></section>
<section class="wrap section"><div class="section-head"><h2>{tr(lang,'Teaching and methods','Docencia y métodos')}</h2></div><div class="cards"><article class="card"><h3>{tr(lang,'Teaching','Docencia')}</h3><p>{tr(lang,'Economics courses at UNSTA, UdeSA and UNT, plus learning materials in project evaluation and capital markets.','Cursos de economía en UNSTA, UdeSA y UNT, además de materiales de evaluación de proyectos y mercado de capitales.')}</p>{link('teaching',lang,c,tr(lang,'Teaching experience →','Experiencia docente →'))}</article><article class="card"><h3>{tr(lang,'Methods & Tools','Métodos y herramientas')}</h3><p>{tr(lang,'Empirical research, statistical programming and geospatial analysis with Stata, R, Python and QGIS.','Investigación empírica, programación estadística y análisis geoespacial con Stata, R, Python y QGIS.')}</p>{link('code',lang,c,tr(lang,'Explore methods & tools →','Explorar métodos y herramientas →'))}</article></div></section>
<section class="wrap section contact-section"><div><h2>{tr(lang,'Contact','Contacto')}</h2><p>{tr(lang,'For research collaborations and academic inquiries.','Para colaboraciones en investigación y consultas académicas.')}</p></div><div class="contact-links">{ext(email,'pbfernandz@gmail.com')}</div></section>'''
def research(lang,c):
    return head(tr(lang,'Research','Investigación'),tr(lang,'My research focuses on applied microeconomics, causal inference and evidence for public policy in Latin America.','Mi investigación se centra en la microeconomía aplicada, la inferencia causal y la evidencia para las políticas públicas en América Latina.'))+f'<div class="wrap content"><h2>{tr(lang,"Research agenda","Agenda de investigación")}</h2>{interests(lang)}<div class="tail"><h2>{tr(lang,"Available papers","Trabajos disponibles")}</h2>{publications(lang,c)}{link("publications",lang,c,cls="button secondary")}</div></div>'
def pubs(lang,c):
    return head(tr(lang,'Publications','Publicaciones'),tr(lang,'Peer-reviewed research and working papers.','Artículos académicos revisados por pares y documentos de trabajo.'))+f'<div class="wrap content"><h2>{tr(lang,"Journal articles","Artículos académicos")}</h2>{publications(lang,c,kind_filter="Journal article")}<div class="tail"><h2>{tr(lang,"Working papers","Documentos de trabajo")}</h2>{publications(lang,c,kind_filter="Working paper")}</div></div>'
def teaching(lang,c):
    entries=[
    ('2024 – '+tr(lang,'Present','Actualidad'),'Universidad del Norte Santo Tomás de Aquino (UNSTA)',tr(lang,'Associate Professor · Economics for Engineers','Profesor asociado · Economía para Ingenieros'),tr(lang,'Microeconomics, macroeconomics and investment project evaluation.','Microeconomía, macroeconomía y evaluación de proyectos de inversión.')),
    ('2020 – 2021','University of San Andrés (UdeSA)' if lang=='en' else 'Universidad de San Andrés (UdeSA)',tr(lang,'Teaching Assistant · Economics I','Asistente de docencia · Economía I'),tr(lang,'Tutorial sessions and exam grading for Lucas Figal Garone and María Edo.','Clases prácticas y corrección de exámenes para Lucas Figal Garone y María Edo.')),
    ('2016 – 2018',tr(lang,'National University of Tucumán (UNT)','Universidad Nacional de Tucumán (UNT)'),tr(lang,'Teaching Assistant','Asistente de docencia'),tr(lang,'Applied Economics, Microeconomics I and Mathematics III.','Economía Aplicada, Microeconomía I y Matemática III.'))]
    timeline=''.join(f'<article><div class="eyebrow">{d}</div><h3>{u}</h3><p><strong>{r}</strong></p><p>{detail}</p></article>' for d,u,r,detail in entries)
    return head(tr(lang,'Teaching','Docencia'),tr(lang,'University teaching in economics and quantitative methods.','Docencia universitaria en economía y métodos cuantitativos.'))+f'<div class="wrap content"><h2>{tr(lang,"Teaching experience","Experiencia docente")}</h2><div class="timeline">{timeline}</div><div class="tail"><h2>{tr(lang,"Learning materials","Material de estudio")}</h2><article class="card"><h3>{tr(lang,"Introduction to Capital Markets & Project Evaluation","Introducción al Mercado de Capitales y Evaluación de Proyectos")}</h3><p>{tr(lang,"Four downloadable modules in Spanish covering project evaluation, financial mathematics, decision criteria and fixed income.","Cuatro módulos descargables sobre evaluación de proyectos, matemática financiera, criterios de decisión y renta fija.")}</p>{link("course",lang,c,tr(lang,"Access course materials →","Acceder a los materiales →"),"button")}</article></div></div>'
def cv(lang,c):
    return head(tr(lang,'Curriculum vitae','Currículum vitae'),tr(lang,'Academic training, professional experience, research and teaching.','Formación académica, experiencia profesional, investigación y docencia.'))+f'<div class="wrap content"><div class="cards"><article class="card"><div class="eyebrow">ENGLISH</div><h3>Curriculum Vitae</h3><p>{tr(lang,"Full CV in English (PDF).","CV completo en inglés (PDF).")}</p>{action(asset("files/cv.pdf",c),tr(lang,"Open PDF ↗","Abrir PDF ↗"))}</article><article class="card"><div class="eyebrow">ESPAÑOL</div><h3>Currículum Vitae</h3><p>{tr(lang,"Full CV in Spanish (PDF).","CV completo en español (PDF).")}</p>{action(asset("files/cv_esp.pdf",c),tr(lang,"Open PDF ↗","Abrir PDF ↗"))}</article></div></div>'
def code(lang,c):
    return head(tr(lang,'Methods & Tools','Métodos y herramientas'),tr(lang,'Quantitative and geospatial methods for applied economic research.','Métodos cuantitativos y geoespaciales para la investigación económica aplicada.'))+f'<div class="wrap content"><div class="cards"><article class="card"><h3>{tr(lang,"Econometrics & statistical programming","Econometría y programación estadística")}</h3><p>{tr(lang,"Data management, applied econometrics, impact evaluation and reproducible empirical workflows.","Gestión de datos, econometría aplicada, evaluación de impacto y flujos de trabajo empíricos reproducibles.")}</p><div class="tags"><span class="tag">Stata</span><span class="tag">R</span><span class="tag">Python</span></div></article><article class="card"><h3>{tr(lang,"Geospatial analysis","Análisis geoespacial")}</h3><p>{tr(lang,"Spatial data processing, cartographic visualization and analysis of territorial information using geographic information systems.","Procesamiento de datos espaciales, visualización cartográfica y análisis de información territorial mediante sistemas de información geográfica.")}</p><div class="tags"><span class="tag">QGIS</span><span class="tag">R</span></div></article></div></div>'
def course(lang,c):
    modules=[('Introducción a la evaluación de proyectos','Valor del dinero en el tiempo, VPN y caso práctico.'),('Matemática financiera y estructura de tasas','Anualidades, perpetuidades, capitalización y tasas.'),('Criterios alternativos y perfil del inversor','Payback, TIR y asignación de activos.'),('Instrumentos de renta fija y mercado local','Instrumentos financieros y sus aplicaciones.')]
    import re
    original=(ROOT/'_redesign/original-pages/mercado-capitales.md').read_text()
    details=re.findall(r'<td style="[^"]*font-size: 0.95em[^"]*">(.+?)</td>',original,re.S)
    lis=''.join(f'<li><div><h3>Parte {i}: {t}</h3><p>{d}</p><details><summary>Ver temario completo</summary><p>{details[i-1].strip() if len(details)==4 else d}</p></details></div>{action(asset(f"assets/pdfs/parte{i}-evaluacion-proyectos.pdf",c),"Abrir PDF ↗",True)}</li>' for i,(t,d) in enumerate(modules,1))
    return head('Introducción al Mercado de Capitales y Proyectos','Material de estudio sobre finanzas, matemática financiera e inversiones.')+f'<div class="wrap content"><h2>Módulos del curso</h2><ul class="course-list">{lis}</ul>{link("teaching","es",c,"← Volver a docencia")}</div>'
functions={'home':home,'research':research,'publications':pubs,'teaching':teaching,'cv':cv,'code':code,'course':course}
for key,func in functions.items():
    for lang in (('es',) if key=='course' else LANGS):
        current=routes[key][lang]
        title=labels[lang].get(key,'Introducción al Mercado de Capitales') if key!='home' else tr(lang,'Economist & Researcher','Economista e investigador')
        desc=tr(lang,'Pablo Fernández — applied microeconomics, impact evaluation and public policy in Latin America.','Pablo Fernández — microeconomía aplicada, evaluación de impacto y políticas públicas en América Latina.')
        target=ROOT/current; target.parent.mkdir(exist_ok=True,parents=True)
        target.write_text(shell(lang,key,title,desc,func(lang,current)),encoding='utf-8')
# Preserve the old about aliases.
for alias in ('about/index.html','about.html','resume/index.html'):
    target=ROOT/alias; target.parent.mkdir(exist_ok=True,parents=True)
    url=relpath('cv/index.html' if alias.startswith('resume/') else 'index.html',str(Path(alias).parent))
    target.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={url}"><link rel="canonical" href="{base + ('cv/' if alias.startswith('resume/') else '')}"><title>Pablo Fernández</title></head><body><a href="{url}">Go to homepage</a></body></html>''',encoding='utf-8')
