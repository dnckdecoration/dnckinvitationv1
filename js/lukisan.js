/* DNCK INVITATION — Lukisan Dunia: peta jelajah dari gambar lukis buatan sendiri.
   Koordinat dalam piksel gambar asli. Tiap papan menutup label yang sudah "tertanam" di gambar
   dengan tombol HTML sendiri, sehingga nama papan tetap bisa diubah dan ada efek dekat/kunjungan. */
(function (G) {
  'use strict';
  const S0 = { mempelai: [250, 58], acara: [235, 58], galeri: [215, 58], photobox: [235, 58], ucapan: [255, 58], hadiah: [215, 58] };
  // t: [x,y] pusat label; s: titik berdiri pemain; tamu: label nama tamu (menutup tulisan "Tamu Undangan"); mulai: titik awal pemain
  const mk = (id, nama, w, h, malam, t, tamu, mulai, lebar) => {
    const st = {};
    Object.keys(S0).forEach((k) => { const c = t[k]; st[k] = { x: c[0], y: c[1], w: (lebar || S0[k][0]), h: S0[k][1], sx: c[2] != null ? c[2] : c[0], sy: c[3] != null ? c[3] : c[1] + 88 }; });
    return { id, nama, src: 'aset/dunia/' + id + '.webp', w, h, malam, st, tamu: { x: tamu[0], y: tamu[1], w: 250, h: 56 }, mulai: { x: mulai[0], y: mulai[1] } };
  };
  const L = {
    l1: mk('l1', 'Taman Joglo', 1024, 1536, false, { mempelai: [506, 468], acara: [208, 669], galeri: [847, 715], photobox: [520, 1215, 505, 1290], ucapan: [187, 985], hadiah: [900, 1028] }, [612, 1027], [600, 1380]),
    l2: mk('l2', 'Festival Neon', 1024, 1536, true, { mempelai: [505, 406], acara: [168, 566], galeri: [853, 566], photobox: [861, 919], ucapan: [189, 919], hadiah: [894, 1203] }, [513, 1121], [505, 1440]),
    l3: mk('l3', 'Paviliun Senja', 1024, 1536, false, { mempelai: [497, 613], acara: [153, 611], galeri: [804, 381], photobox: [850, 825], ucapan: [177, 1024], hadiah: [876, 1098] }, [560, 997], [592, 1230]),
    l4: mk('l4', 'Ngarai Senja', 1024, 1536, false, { mempelai: [369, 319], acara: [156, 544], galeri: [834, 410], photobox: [851, 755], ucapan: [189, 863], hadiah: [890, 1018] }, [535, 1019], [610, 1340]),
    l5: mk('l5', 'Taman Bunga Senja', 1024, 1536, false, { mempelai: [310, 324], acara: [150, 568], galeri: [766, 381], photobox: [858, 779], ucapan: [174, 889], hadiah: [879, 1063] }, [547, 885], [544, 1105]),
    l6: mk('l6', 'Gerbang Bunga', 1024, 1536, false, { mempelai: [427, 345], acara: [153, 565], galeri: [839, 447], photobox: [845, 795], ucapan: [190, 952], hadiah: [873, 1069] }, [503, 1048], [595, 1310]),
    l7: mk('l7', 'Air Terjun Senja', 1024, 1536, false, { mempelai: [461, 308], acara: [169, 460], galeri: [858, 487], photobox: [853, 845], ucapan: [202, 860], hadiah: [887, 1073] }, [529, 1021], [573, 1260]),
    l8: mk('l8', 'Taman Papan Kayu', 864, 1821, false, { mempelai: [327, 447], acara: [142, 689], galeri: [705, 492], photobox: [723, 977], ucapan: [155, 1050], hadiah: [721, 1250] }, [456, 1363], [456, 1600], 205),
    l9: mk('l9', 'Taman Kolam', 872, 1802, false, { mempelai: [423, 405], acara: [134, 621], galeri: [745, 634], photobox: [740, 963], ucapan: [150, 1031], hadiah: [755, 1210] }, [440, 1185], [500, 1480]),
    l10: mk('l10', 'Taman Air Mancur', 872, 1804, false, { mempelai: [411, 398], acara: [139, 566], galeri: [711, 602], photobox: [708, 921], ucapan: [144, 1090], hadiah: [740, 1229] }, [458, 1176], [511, 1350])
  };
  // adegan vektor -> lukisan yang paling cocok suasananya
  const PETA = { joglo: 'l1', kota: 'l2', angkasa: 'l2', salju: 'l2', hutan: 'l10', taman: 'l3', lavender: 'l3', gurun: 'l4', gunung: 'l5', sakura: 'l5', kastil: 'l6', pantai: 'l7', lentera: 'l8', pagoda: 'l9' };
  /** d: doc.dunia. 'vektor' / false mematikan; id 'l1'..'l10' memilih manual; selain itu otomatis dari adegan. */
  function pilih(d) {
    const v = d && d.lukisan;
    if (v === 'vektor' || v === false) return null;
    return L[v] || L[PETA[d && d.adegan]] || null;
  }
  G.Lukisan = { L, PETA, pilih, daftar: () => Object.keys(L).map((k) => [k, L[k].nama]) };
})(window);
