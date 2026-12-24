import os, shutil, json
NM='/home/claude/kerja/font/node_modules/@fontsource'
OUT='/home/claude/kerja/app'
# (kategori, [(famili, id, bobot, subset)])
S=[
('Tulisan tangan anggun',[('Italianno','italianno',[400]),('Great Vibes','great-vibes',[400]),('Parisienne','parisienne',[400]),('Imperial Script','imperial-script',[400]),('Allura','allura',[400]),('Alex Brush','alex-brush',[400]),('Sacramento','sacramento',[400]),('Pinyon Script','pinyon-script',[400]),('Tangerine','tangerine',[400]),('Rouge Script','rouge-script',[400]),('Petit Formal Script','petit-formal-script',[400]),('Monsieur La Doulaise','monsieur-la-doulaise',[400]),('Mea Culpa','mea-culpa',[400]),('WindSong','windsong',[400]),('Birthstone','birthstone',[400]),('Dancing Script','dancing-script',[600])]),
('Tulisan tangan santai',[('Cookie','cookie',[400]),('Satisfy','satisfy',[400]),('Kaushan Script','kaushan-script',[400]),('Yellowtail','yellowtail',[400]),('Pacifico','pacifico',[400]),('Courgette','courgette',[400]),('Marck Script','marck-script',[400]),('Caveat','caveat',[400,700]),('Shadows Into Light','shadows-into-light',[400]),('Indie Flower','indie-flower',[400]),('Kalam','kalam',[400,700]),('Handlee','handlee',[400]),('Amatic SC','amatic-sc',[400,700])]),
('Serif klasik',[('Cormorant Garamond','cormorant-garamond',[400,700]),('Cormorant','cormorant',[400,700]),('Playfair Display','playfair-display',[500,700]),('Lora','lora',[400,700]),('Libre Baskerville','libre-baskerville',[400,700]),('EB Garamond','eb-garamond',[400,700]),('Crimson Text','crimson-text',[400,700]),('Spectral','spectral',[400,700]),('Old Standard TT','old-standard-tt',[400,700]),('Marcellus','marcellus',[400]),('Forum','forum',[400]),('Gilda Display','gilda-display',[400]),('Italiana','italiana',[400]),('Bellefair','bellefair',[400]),('Rufina','rufina',[400,700]),('Prata','prata',[400])]),
('Serif tegas',[('Bodoni Moda','bodoni-moda',[500]),('Cinzel','cinzel',[500]),('Cinzel Decorative','cinzel-decorative',[400,700]),('DM Serif Display','dm-serif-display',[400]),('Abril Fatface','abril-fatface',[400]),('Yeseva One','yeseva-one',[400]),('Fraunces','fraunces',[400,700]),('Libre Caslon Display','libre-caslon-display',[400]),('Limelight','limelight',[400])]),
('Sans modern',[('Poppins','poppins',[400,600]),('Montserrat','montserrat',[400,700]),('Raleway','raleway',[400,700]),('Lato','lato',[400,700]),('Open Sans','open-sans',[400,700]),('Inter','inter',[400,700]),('Josefin Sans','josefin-sans',[400]),('Quicksand','quicksand',[400,700]),('Nunito','nunito',[400,700,800]),('Figtree','figtree',[400,700]),('Outfit','outfit',[400,700]),('Jost','jost',[400,700]),('Barlow','barlow',[400,700]),('Hanken Grotesk','hanken-grotesk',[400,700]),('Alegreya Sans','alegreya-sans',[400,700]),('Work Sans','work-sans',[400,700]),('DM Sans','dm-sans',[400,700]),('Manrope','manrope',[400,700]),('Plus Jakarta Sans','plus-jakarta-sans',[400,700]),('Karla','karla',[400,700]),('Mulish','mulish',[400,700]),('Questrial','questrial',[400]),('Tenor Sans','tenor-sans',[400]),('Cabin','cabin',[400,700])]),
('Dekoratif',[('Shrikhand','shrikhand',[400]),('Baloo 2','baloo-2',[700]),('Poiret One','poiret-one',[400]),('Syncopate','syncopate',[400,700]),('Comfortaa','comfortaa',[400,700]),('Righteous','righteous',[400]),('Fredoka','fredoka',[400,700]),('Playball','playball',[400])]),
('Arab',[('Amiri','amiri',[400],'arabic'),('Scheherazade New','scheherazade-new',[400,700],'arabic'),('Lateef','lateef',[400],'arabic')]),
]
os.makedirs(OUT+'/huruf',exist_ok=True)
css=['/* Semua huruf berlisensi OFL dan disimpan sendiri. */']
kat={}; hilang=[]; total=0
for k,lst in S:
    kat[k]=[]
    for e in lst:
        fam,id_,bw=e[0],e[1],e[2]; sub=e[3] if len(e)>3 else 'latin'
        ada=False
        for w in bw:
            src=f'{NM}/{id_}/files/{id_}-{sub}-{w}-normal.woff2'
            if not os.path.exists(src): hilang.append((fam,w)); continue
            dst=f'{OUT}/huruf/{id_}-{sub}-{w}.woff2'
            shutil.copy(src,dst); total+=os.path.getsize(dst); ada=True
            css.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(../huruf/{id_}-{sub}-{w}.woff2) format('woff2')}}")
        if ada: kat[k].append(fam)
# pertahankan italic Bodoni yang sudah ada
css.append("@font-face{font-family:'Bodoni Moda';font-weight:500;font-style:italic;font-display:swap;src:url(../huruf/bodoni-moda-latin-500-italic.woff2) format('woff2')}")
open(OUT+'/css/huruf.css','w').write('\n'.join(css)+'\n')
open(OUT+'/js/huruf.js','w').write('/* Pustaka huruf per jenis. Dibuat oleh buat/huruf.py */\n(function(G){G.HURUF_KAT='+json.dumps(kat,ensure_ascii=False)+';G.HURUF=[].concat.apply([],Object.values(G.HURUF_KAT));})(window);\n')
print('KB',total//1024,'hilang',hilang,'jumlah',sum(len(v) for v in kat.values()))
