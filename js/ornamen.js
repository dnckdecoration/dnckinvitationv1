/**
 * Ornamen Dunia Jelajah: hiasan pesta pernikahan yang digambar sendiri dengan kode (SVG), bukan salinan karya pihak lain.
 * G.Ornamen.lapis(adegan, c, mm, st) -> { bawah, atas }: bawah = hiasan di tanah (di bawah papan), atas = hiasan gantung dan melayang.
 * G.Ornamen.sudut() -> HTML bingkai sudut berornamen (warna mengikuti --jl-ak).
 */
(function (G) {
  'use strict';
  const rn = (s) => { let h = s * 2654435761 % 4294967296; return () => { h = (h * 1664525 + 1013904223) % 4294967296; return h / 4294967296; }; };
  const bz = (x0, y0, cx, cy, x1, y1, t) => [(1 - t) * (1 - t) * x0 + 2 * (1 - t) * t * cx + t * t * x1, (1 - t) * (1 - t) * y0 + 2 * (1 - t) * t * cy + t * t * y1];
  const warna = ['#C8D86A', '#9CCB6A'];

  /** Tali lampu: kawat melengkung dengan bohlam bercahaya yang berkedip. */
  const taliLampu = (y0, sag, n, c, mm, sd) => {
    const r = rn(sd); let o = `<path d="M-10 ${y0}Q200 ${y0 + sag} 410 ${y0}" stroke="${c.h3}" stroke-width="1.4" fill="none" opacity=".8"/>`;
    for (let i = 0; i <= n; i++) {
      const [x, y] = bz(-10, y0, 200, y0 + sag, 410, y0, i / n), f = ['#FFE9A8', c.mt, '#FFD27A', c.e][i % 4];
      o += `<g class="dn-kl" style="animation-delay:${(r() * 3).toFixed(1)}s"><circle cx="${x.toFixed(0)}" cy="${(y + 5).toFixed(0)}" r="${mm ? 9 : 6}" fill="${f}" opacity="${mm ? .3 : .2}"/><circle cx="${x.toFixed(0)}" cy="${(y + 5).toFixed(0)}" r="2.8" fill="${f}"/></g>`;
    }
    return o;
  };
  /** Umbul-umbul segitiga warna-warni di sepanjang tali. */
  const umbul = (y0, sag, n, c) => {
    let o = `<path d="M-10 ${y0}Q200 ${y0 + sag} 410 ${y0}" stroke="${c.h3}" stroke-width="1.2" fill="none"/>`;
    const w = [c.a, c.e, c.b, c.mt];
    for (let i = 1; i < n; i++) { const [x, y] = bz(-10, y0, 200, y0 + sag, 410, y0, i / n); o += `<path d="M${(x - 7).toFixed(0)} ${y.toFixed(0)}L${(x + 7).toFixed(0)} ${y.toFixed(0)}L${x.toFixed(0)} ${(y + 17).toFixed(0)}Z" fill="${w[i % 4]}" stroke="rgba(0,0,0,.18)" stroke-width=".7"/>`; }
    return o;
  };
  /** Kembar mayang: rangkaian janur dan bunga yang tinggi di sisi pelaminan. */
  const kembar = (x, y, s, c) => {
    const lf = (dx, dy, rot, f) => `<path d="M0 0C${6 * dx} ${-10} ${14 * dx} ${-14} ${24 * dx} ${-8}C${16 * dx} ${-4} ${8 * dx} ${-2} 0 0Z" transform="translate(0 ${dy}) rotate(${rot})" fill="${f}"/>`;
    let o = `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="4" rx="16" ry="4" fill="#000" opacity=".2"/><path d="M-8 4L-5-6H5L8 4Z" fill="${c.a}"/><path d="M0-6V-120" stroke="#7A5A2B" stroke-width="2.600" stroke-linecap="round"/>`;
    [-30, -52, -74, -96].forEach((dy, i) => { o += lf(1, dy, -10 + i * 6, warna[i % 2]) + lf(-1, dy - 4, 10 - i * 6, warna[(i + 1) % 2]); });
    [[-12, -62], [12, -84], [-10, -102], [9, -44]].forEach(([dx, dy], i) => { o += `<circle cx="${dx}" cy="${dy}" r="4.200" fill="${[c.e, c.a, '#FFFFFF', c.e][i]}"/><circle cx="${dx}" cy="${dy}" r="1.500" fill="#FFE08A"/>`; });
    o += `<path d="M0-120C-6-130-2-138 0-142C2-138 6-130 0-120Z" fill="${c.e}"/><path d="M-14-78V-60M14-90V-70M-18-50V-34" stroke="#FFFFFF" stroke-width="1.200" stroke-dasharray="1.500 2.500"/></g>`;
    return o;
  };
  const pot = (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="3" rx="10" ry="3" fill="#000" opacity=".2"/><path d="M-8-8H8L6 2H-6Z" fill="${k}"/><rect x="-9" y="-11" width="18" height="4" rx="2" fill="${c.h3}"/><g><circle cx="-5" cy="-17" r="5" fill="${c.h2}"/><circle cx="5" cy="-16" r="5" fill="${c.h2}"/><circle cx="0" cy="-21" r="5.500" fill="${c.h2}"/></g><circle cx="-5" cy="-19" r="2.200" fill="${c.a}"/><circle cx="4" cy="-22" r="2.400" fill="${c.e}"/><circle cx="6" cy="-15" r="2" fill="#FFFFFF"/></g>`;
  const pagar = (x, y, n, c, k) => { let o = ''; const w = 16 * n; o += `<path d="M${x} ${y - 14}H${x + w}M${x} ${y - 5}H${x + w}" stroke="${k}" stroke-width="2.600" stroke-linecap="round"/>`; for (let i = 0; i <= n; i++) o += `<rect x="${x + i * 16 - 2}" y="${y - 22}" width="4" height="24" rx="1.500" fill="${k}"/><circle cx="${x + i * 16}" cy="${y - 23}" r="2.600" fill="${i % 2 ? c.e : c.a}"/>`; return `<ellipse cx="${x + w / 2}" cy="${y + 2}" rx="${w / 2 + 4}" ry="3" fill="#000" opacity=".16"/>${o}`; };
  const kolam = (x, y, c, mm) => {
    const air = mm ? c.mt : c.l2; let o = `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="43" ry="16" fill="${c.h3}"/><ellipse rx="40" ry="13" fill="${air}" opacity=".9"/><ellipse cx="-8" cy="-3" rx="22" ry="5" fill="#FFFFFF" opacity=".22"/><g fill="none" stroke="#FFFFFF" stroke-width=".9" opacity=".5"><ellipse cx="14" cy="2" rx="9" ry="2.600"/><ellipse cx="14" cy="2" rx="14" ry="4.200"/></g>`;
    [[-20, 1, 1], [8, -3, .8], [24, 4, .9]].forEach(([dx, dy, s], i) => { o += `<ellipse cx="${dx}" cy="${dy}" rx="${10 * s}" ry="${3.600 * s}" fill="${c.h2}"/><path d="M${dx} ${dy}L${dx + 8 * s} ${dy - 2}" stroke="${air}" stroke-width="1"/>`; if (i !== 1) o += `<g transform="translate(${dx + 2} ${dy - 3})">${[0, 1, 2, 3, 4].map((k) => `<ellipse rx="2.200" ry="5" cy="-3" transform="rotate(${-50 + k * 25})" fill="${i ? c.e : '#F8B6CB'}"/>`).join('')}<circle r="1.600" cy="-1" fill="#FFE08A"/></g>`; });
    return o + '</g>';
  };
  const karpet = (c) => `<path d="M178 342L222 342L232 420L168 420Z" fill="${c.h3}" opacity=".5"/><path d="M182 344L218 344L227 418L173 418Z" fill="${c.a}"/><path d="M182 344L173 418M218 344L227 418" stroke="${c.e}" stroke-width="2.400"/><g fill="${c.e}" opacity=".85">${[364, 386, 406].map((y) => `<path d="M200 ${y - 6}l6 6l-6 6l-6-6Z"/>`).join('')}</g>`;
  const melati = (c, kayu) => { let o = ''; for (let i = -6; i <= 6; i++) { const x = 200 + i * 14, n = 3 + ((i + 6) * 3) % 4; o += `<path d="M${x} 243V${243 + n * 6}" stroke="#6BA06B" stroke-width=".8"/>`; for (let j = 0; j < n; j++) o += `<circle cx="${x}" cy="${246 + j * 6}" r="2.100" fill="#FFFFFF" stroke="rgba(0,0,0,.15)" stroke-width=".5"/>`; o += `<circle cx="${x}" cy="${246 + n * 6}" r="2.600" fill="${i % 2 ? c.e : c.a}"/>`; } return o; };
  const tirai = (c) => `<path d="M104 244C98 280 104 306 112 330L126 330C118 304 118 276 128 246Z" fill="${c.a}"/><path d="M296 244C302 280 296 306 288 330L274 330C282 304 282 276 272 246Z" fill="${c.a}"/><path d="M110 250C108 280 112 304 118 326M290 250C292 280 288 304 282 326" stroke="${c.e}" stroke-width="1.500" fill="none" opacity=".8"/><path d="M104 250Q116 270 128 250M296 250Q284 270 272 250" stroke="${c.e}" stroke-width="3" fill="none"/>`;
  const gapura = (c, kayuT) => {
    let o = `<g transform="translate(200 776)"><path d="M-64-56Q0-26 64-56" stroke="#5E9A5E" stroke-width="5" fill="none" stroke-linecap="round"/>`;
    for (let i = 0; i <= 12; i++) { const [x, y] = bz(-64, -56, 0, -26, 64, -56, i / 12); o += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${i % 3 === 0 ? 5 : 3.600}" fill="${[c.e, c.a, '#FFFFFF'][i % 3]}"/>`; }
    o += `<rect x="-52" y="-104" width="104" height="20" rx="7" fill="${c.b}" stroke="${kayuT}" stroke-width="2.500"/><path d="M-44-94H44" stroke="${c.a}" stroke-width="1" stroke-dasharray="2 3"/><text x="0" y="-89.500" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="8.500" fill="${kayuT}" letter-spacing="1">SELAMAT DATANG</text>`;
    o += [-56, 56].map((x) => `<g transform="translate(${x} 0)"><ellipse cy="6" rx="12" ry="3" fill="#000" opacity=".2"/><rect x="-9" y="-10" width="18" height="14" rx="3" fill="${c.h3}"/>${[-4, 0, 4].map((dx, i) => `<circle cx="${dx}" cy="-16" r="5.500" fill="${[c.a, c.e, '#FFFFFF'][i]}"/>`).join('')}<circle cx="-7" cy="-22" r="4" fill="${c.e}"/><circle cx="7" cy="-22" r="4" fill="${c.a}"/></g>`).join('');
    return o + '</g>';
  };

  // ---------- Hiasan khas tiap adegan (berdiri di tanah) ----------
  const TEMA = {
    joglo: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="3" rx="22" ry="5" fill="#000" opacity=".2"/><path d="M0 0C-24-2-28-44 0-82C28-44 24-2 0 0Z" fill="${c.a}" stroke="${k}" stroke-width="2"/><path d="M0-6C-14-8-16-40 0-68C16-40 14-8 0-6Z" fill="${c.e}" opacity=".85"/><path d="M0-62V-12M-8-48C-3-40-3-24-8-16M8-48C3-40 3-24 8-16" stroke="${k}" stroke-width="1.500" fill="none"/><circle cx="0" cy="-32" r="5" fill="${c.b}" stroke="${k}"/><rect x="-18" y="-2" width="36" height="5" rx="2" fill="${k}"/></g>`,
    taman: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="30" ry="6" fill="#000" opacity=".2"/><path d="M-30-58L0-86L30-58Z" fill="${c.a}"/><path d="M-30-58H30" stroke="${c.e}" stroke-width="3"/><path d="M-26-58V0M26-58V0M0-58V-52" stroke="${k}" stroke-width="3.500"/><path d="M-26-30Q0-22 26-30" stroke="${c.e}" stroke-width="2" fill="none"/>${[-22, -10, 4, 16].map((dx, i) => `<circle cx="${dx}" cy="${-54 + (i % 2) * 5}" r="3.400" fill="${[c.e, '#FFFFFF', c.a, c.e][i]}"/>`).join('')}<circle cx="0" cy="-88" r="3" fill="${c.mt}"/><rect x="-18" y="-10" width="36" height="6" rx="2" fill="${k}"/></g>`,
    lentera: (x, y, c) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="28" ry="6" fill="#000" opacity=".22"/>${[[-14, 0, 1], [10, 2, .75], [26, 3, .5]].map(([dx, dy, s]) => `<g transform="translate(${dx} ${dy}) scale(${s})"><circle cy="-34" r="40" fill="${c.mt}" opacity=".13" class="dn-kl"/><rect x="-4.500" y="-34" width="9" height="34" rx="3" fill="#EFE6D6"/><path d="M-26-30C-26-62 26-62 26-30Z" fill="${c.a}"/><g fill="#FFFFFF" opacity=".85"><circle cx="-12" cy="-44" r="3.600"/><circle cx="6" cy="-50" r="4.400"/><circle cx="16" cy="-38" r="3"/></g></g>`).join('')}</g>`,
    pantai: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="32" ry="6" fill="#000" opacity=".2"/><path d="M-26-10L26-10L18 2H-18Z" fill="${k}"/><path d="M-26-10H26" stroke="${c.e}" stroke-width="2.500"/><rect x="-1.500" y="-70" width="3" height="60" fill="${k}"/><path d="M2-68C26-52 28-30 22-14H2Z" fill="#FFFFFF"/><path d="M-3-60C-20-48-22-30-18-18H-3Z" fill="${c.a}"/><path d="M0-72L12-76L0-80Z" fill="${c.e}"/></g>`,
    kota: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="22" ry="5" fill="#000" opacity=".2"/><rect x="-2" y="-84" width="4" height="86" fill="${k}"/><g class="dn-kl"><circle cy="-100" r="34" fill="${c.e}" opacity=".18"/><path d="M0-82C-30-100-22-124 0-108C22-124 30-100 0-82Z" fill="none" stroke="${c.e}" stroke-width="5" stroke-linejoin="round"/><path d="M0-82C-30-100-22-124 0-108C22-124 30-100 0-82Z" fill="none" stroke="#FFFFFF" stroke-width="1.500" opacity=".8"/></g>${[[-16, -58, c.a], [0, -64, c.e], [16, -56, '#FFFFFF']].map(([dx, dy, f]) => `<path d="M${dx + 14} 0C${dx + 14} -20 ${dx} -34 ${dx} ${dy + 10}" stroke="${k}" stroke-width=".8" fill="none" opacity=".6"/><ellipse cx="${dx}" cy="${dy}" rx="9" ry="11" fill="${f}"/>`).join('')}</g>`,
    kastil: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="32" ry="7" fill="#000" opacity=".2"/><ellipse cy="-2" rx="30" ry="8" fill="${c.h3}"/><ellipse cy="-5" rx="26" ry="6" fill="${c.l2}"/><path d="M-4-4V-34M4-4V-34" stroke="${c.h3}" stroke-width="4"/><ellipse cy="-36" rx="16" ry="5" fill="${c.h2}"/><ellipse cy="-38" rx="13" ry="3.600" fill="${c.l2}"/><path d="M0-40V-58" stroke="${c.h3}" stroke-width="3"/><g fill="none" stroke="${c.mt}" stroke-width="2" stroke-linecap="round"><path d="M0-58Q-14-60-18-44M0-58Q14-60 18-44M0-58Q-6-70-9-52M0-58Q6-70 9-52"/></g><circle cx="0" cy="-58" r="3" fill="${c.mt}"/></g>`,
    hutan: (x, y, c) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="26" ry="5" fill="#000" opacity=".22"/>${[[-14, 0, 1], [12, 2, .8], [-2, 5, .55]].map(([dx, dy, s]) => `<g transform="translate(${dx} ${dy}) scale(${s})"><circle cy="-30" r="34" fill="${c.mt}" opacity=".14" class="dn-kl"/><rect x="-4" y="-30" width="8" height="30" rx="3" fill="#EFE6D6"/><path d="M-24-28C-24-58 24-58 24-28Z" fill="${c.e}"/><g fill="#FFFFFF" opacity=".9"><circle cx="-10" cy="-42" r="3.400"/><circle cx="8" cy="-46" r="4"/><circle cx="14" cy="-35" r="2.600"/></g></g>`).join('')}</g>`,
    angkasa: (x, y, c) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="26" ry="5" fill="#000" opacity=".22"/>${[[-14, 0, -8, 1], [10, 2, 10, .8], [24, 3, 22, .5]].map(([dx, dy, r, s]) => `<g transform="translate(${dx} ${dy}) rotate(${r}) scale(${s})"><circle cy="-24" r="34" fill="${c.mt}" opacity=".12" class="dn-kl"/><path d="M0 0L-12-24L0-64L12-24Z" fill="${c.a}"/><path d="M0 0L12-24L0-64Z" fill="#000" opacity=".22"/><path d="M0-64L-5-36L0-6" stroke="#FFFFFF" stroke-width="1.500" fill="none" opacity=".6"/></g>`).join('')}</g>`,
    pagoda: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="26" ry="5" fill="#000" opacity=".2"/><rect x="-24" y="-60" width="7" height="62" fill="${c.a}"/><rect x="17" y="-60" width="7" height="62" fill="${c.a}"/><path d="M-36-62Q0-80 36-62L36-54Q0-72-36-54Z" fill="${c.a}"/><path d="M-30-46H30" stroke="${c.a}" stroke-width="5"/><path d="M-36-62Q0-80 36-62" stroke="${c.e}" stroke-width="2" fill="none"/><g class="dn-ay"><circle cx="0" cy="-34" r="8" fill="${c.e}"/><path d="M0-42V-46" stroke="${k}" stroke-width="1.500"/></g></g>`,
    sakura: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="24" ry="5" fill="#000" opacity=".2"/><rect x="-5" y="-20" width="10" height="22" fill="#CFC8BF"/><rect x="-12" y="-26" width="24" height="7" rx="2" fill="#E2DCD3"/><rect x="-9" y="-40" width="18" height="14" fill="#CFC8BF"/><rect x="-9" y="-40" width="18" height="14" fill="${c.mt}" opacity=".5"/><path d="M-16-40Q0-56 16-40Z" fill="#B7AFA5"/><circle cy="-58" r="3" fill="#B7AFA5"/><g transform="translate(34 0)"><path d="M0-60V0" stroke="${k}" stroke-width="2"/><path d="M-26-40Q0-76 26-40Z" fill="${c.a}"/><path d="M-26-40Q-13-34 0-40Q13-34 26-40" fill="${c.e}" opacity=".8"/></g></g>`,
    gurun: (x, y, c) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="28" ry="5" fill="#000" opacity=".2"/><g fill="${c.tn}"><rect x="-7" y="-52" width="14" height="54" rx="7"/><path d="M-7-26H-18V-42A5 5 0 0 1 -8-42V-30H-7Z"/><path d="M7-18H18V-34A5 5 0 0 0 8-34V-22H7Z"/></g><path d="M-3-50V0" stroke="#FFFFFF" stroke-width="1" opacity=".3"/><circle cx="0" cy="-54" r="4" fill="${c.e}"/><g transform="translate(30 0)"><path d="M-8-26C-14-14-12-4-6 2H6C12-4 14-14 8-26Z" fill="${c.a}"/><rect x="-5" y="-30" width="10" height="5" fill="${c.a}"/><path d="M-10-14H10" stroke="${c.e}" stroke-width="2"/></g></g>`,
    salju: (x, y, c) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="22" ry="5" fill="#000" opacity=".18"/><circle cy="-10" r="14" fill="#FFFFFF"/><circle cy="-34" r="10.500" fill="#FFFFFF"/><circle cy="-10" r="14" fill="#B8C8E8" opacity=".35"/><circle cx="-3.500" cy="-37" r="1.400" fill="#222"/><circle cx="3.500" cy="-37" r="1.400" fill="#222"/><path d="M0-34L9-32L0-31Z" fill="#E8803A"/><path d="M-11-26H11V-22H-11Z" fill="${c.a}"/><path d="M-10-24L-12-14" stroke="${c.a}" stroke-width="3"/><path d="M-11-44H11M-8-44V-54H8V-44" stroke="#2A2A2E" stroke-width="2.500" fill="#2A2A2E"/><circle cy="-12" r="1.500" fill="#222"/><circle cy="-6" r="1.500" fill="#222"/></g>`,
    gunung: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="32" ry="6" fill="#000" opacity=".2"/><path d="M-32 0L0-52L32 0Z" fill="${c.a}"/><path d="M0-52L32 0H6Z" fill="#000" opacity=".22"/><path d="M-9 0L0-26L9 0Z" fill="${c.h3}"/><path d="M0-52V-66" stroke="${k}" stroke-width="2"/><path d="M0-66L14-62L0-58Z" fill="${c.e}"/><path d="M-32 0Q0-8 32 0" stroke="${c.e}" stroke-width="2" fill="none"/></g>`,
    lavender: (x, y, c, k) => `<g transform="translate(${x} ${y})"><ellipse cy="4" rx="28" ry="5" fill="#000" opacity=".2"/><rect x="-26" y="-14" width="52" height="8" rx="3" fill="${k}"/><rect x="-22" y="-6" width="5" height="10" fill="${k}"/><rect x="17" y="-6" width="5" height="10" fill="${k}"/><rect x="-26" y="-32" width="52" height="6" rx="3" fill="${k}"/><rect x="-24" y="-32" width="5" height="18" fill="${k}"/><rect x="19" y="-32" width="5" height="18" fill="${k}"/>${[-30, 30].map((dx) => `<g transform="translate(${dx} 0)">${[-5, 0, 5].map((o) => `<path d="M${o} 2V-26" stroke="${c.h2}" stroke-width="1.500"/><path d="M${o} -26l-2-8M${o} -26l2-8M${o} -26V-36" stroke="${c.a}" stroke-width="2.600" stroke-linecap="round"/>`).join('')}</g>`).join('')}</g>`
  };
  TEMA.hutan = TEMA.hutan; TEMA.sakura = TEMA.sakura;

  /** Kelopak dan kupu-kupu yang melayang (animasi CSS: jl-ptl dan jl-kup). */
  function melayang(c, mm) {
    const r = rn(42); let o = '';
    for (let i = 0; i < 14; i++) o += `<ellipse class="jl-ptl" style="--x:${(r() * 380 + 10).toFixed(0)}px;--y:${(340 + r() * 220).toFixed(0)}px;--d:${(7 + r() * 6).toFixed(1)}s;animation-delay:-${(r() * 12).toFixed(1)}s;--g:${(r() * 60 - 30).toFixed(0)}px" rx="4.200" ry="2.400" fill="${[c.e, c.a, '#FFFFFF'][i % 3]}" opacity=".85"/>`;
    if (!mm) for (let i = 0; i < 5; i++) { const f = [c.e, c.a, '#FFE08A', '#FFFFFF', c.mt][i]; o += `<g class="jl-kup" style="--x:${(40 + r() * 320).toFixed(0)}px;--y:${(420 + r() * 300).toFixed(0)}px;--d:${(9 + r() * 6).toFixed(1)}s;animation-delay:-${(r() * 9).toFixed(1)}s"><g class="jl-say"><ellipse cx="-4" cy="-1" rx="4.800" ry="3.600" fill="${f}" stroke="rgba(0,0,0,.25)" stroke-width=".5"/><ellipse cx="4" cy="-1" rx="4.800" ry="3.600" fill="${f}" stroke="rgba(0,0,0,.25)" stroke-width=".5"/></g><rect x="-.6" y="-3" width="1.200" height="7" rx=".6" fill="#222"/></g>`; }
    return o;
  }


  // ---------- Lapisan meriah: kembang api, balon, konfeti, lampu sorot, lampion terbang, hati ----------
  const esc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (m) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
  const kembangApi = (c, mm) => {
    const r = rn(77), W = [c.e, c.a, '#FFE08A', '#FFFFFF', c.mt]; let o = '';
    [[62, 150], [338, 128], [200, 92], [126, 214], [286, 206], [30, 236]].forEach(([x, y, ], i) => {
      const f = W[i % 5], g = W[(i + 2) % 5];
      let rays = '';
      for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, r1 = 7, r2 = 24 + (k % 2) * 8; rays += `<path d="M${(Math.cos(a) * r1).toFixed(1)} ${(Math.sin(a) * r1).toFixed(1)}L${(Math.cos(a) * r2).toFixed(1)} ${(Math.sin(a) * r2).toFixed(1)}" stroke="${k % 2 ? f : g}" stroke-width="2.200" stroke-linecap="round"/><circle cx="${(Math.cos(a) * (r2 + 5)).toFixed(1)}" cy="${(Math.sin(a) * (r2 + 5)).toFixed(1)}" r="1.600" fill="${k % 2 ? g : f}"/>`; }
      o += `<g style="translate:${x}px ${y}px"><g class="jl-api" style="animation-delay:${(i * .9 + r() * .6).toFixed(1)}s">${rays}<circle r="4" fill="#FFFFFF"/></g></g>`;
    });
    return o;
  };
  const balon = (x, y, s, f, tali) => `<g class="dn-ay" style="animation-delay:-${(x % 7) / 2}s" transform="translate(${x} ${y}) scale(${s})"><path d="M0 22C-4 40 4 54 0 ${tali}" stroke="rgba(0,0,0,.4)" stroke-width=".9" fill="none"/><path d="M0 22L-3.500 27H3.500Z" fill="${f}"/><ellipse rx="13" ry="16" fill="${f}" stroke="rgba(0,0,0,.18)" stroke-width=".8"/><ellipse cx="-4.500" cy="-6" rx="3.200" ry="5.500" fill="#FFFFFF" opacity=".5" transform="rotate(18 -4.500 -6)"/></g>`;
  const gugus = (x, y, c, tali) => [[-16, -6, '#FFFFFF'], [0, -22, c.a], [16, -4, c.e], [-6, 6, c.e], [10, 10, c.mt]].map(([dx, dy, f], i) => balon(x + dx, y + dy, .8 + (i % 2) * .15, f, tali)).join('');
  const sorot = (c, mm) => `<defs><linearGradient id="jlsr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${mm ? '#FFFFFF' : c.mt}" stop-opacity="${mm ? .5 : .3}"/><stop offset="1" stop-color="${mm ? c.mt : '#FFFFFF'}" stop-opacity="0"/></linearGradient></defs><path class="jl-sr" style="transform-origin:28px 150px;animation-delay:-1s" d="M28 150L118 350L190 350Z" fill="url(#jlsr)"/><path class="jl-sr b" style="transform-origin:372px 150px" d="M372 150L282 350L210 350Z" fill="url(#jlsr)"/><circle cx="28" cy="150" r="6" fill="${c.mt}"/><circle cx="372" cy="150" r="6" fill="${c.mt}"/><path d="M28 150V120M372 150V120" stroke="${c.h3}" stroke-width="3"/>`;
  const lenteraTerbang = (c, mm) => { const r = rn(31); let o = ''; for (let i = 0; i < 7; i++) { const f = [c.e, c.a, '#FFB347', c.mt][i % 4]; o += `<g class="jl-lt" style="--x:${(24 + r() * 350).toFixed(0)}px;--g:${(r() * 50 - 25).toFixed(0)}px;--d:${(16 + r() * 9).toFixed(1)}s;animation-delay:-${(r() * 20).toFixed(1)}s"><circle cy="-4" r="22" fill="${f}" opacity="${mm ? .28 : .16}"/><path d="M-8-12H8L10 6H-10Z" fill="${f}"/><path d="M-8-12H8L7-14H-7Z" fill="${c.h3}"/><ellipse cy="-1" rx="3" ry="5" fill="#FFF6D0" opacity=".85"/></g>`; } return o; };
  const hatiTerbang = (c) => { let o = ''; for (let i = 0; i < 6; i++) o += `<path class="jl-ht" style="--x:${(184 + (i % 3) * 14).toFixed(0)}px;--g:${(i % 2 ? 26 : -26)}px;animation-delay:${(i * .75).toFixed(2)}s" d="M0 4C-9-4-6-12 0-7C6-12 9-4 0 4Z" fill="${[c.a, c.e, '#F8B6CB'][i % 3]}" stroke="rgba(0,0,0,.15)" stroke-width=".5"/>`; return o; };
  const konfeti = (c) => { const r = rn(5), W = [c.a, c.e, '#FFE08A', '#FFFFFF', c.mt, '#7CC4E8']; let o = ''; for (let i = 0; i < 34; i++) o += `<rect class="jl-kf" style="--x:${(r() * 396).toFixed(0)}px;--y:${(300 + r() * 220).toFixed(0)}px;--g:${(r() * 50 - 25).toFixed(0)}px;--d:${(5 + r() * 5).toFixed(1)}s;animation-delay:-${(r() * 10).toFixed(1)}s" width="${(4 + r() * 3).toFixed(1)}" height="${(2 + r() * 2).toFixed(1)}" fill="${W[i % 6]}"/>`; return o; };
  const bannerNama = (c, nama, kayuT) => {
    const t = nama.filter(Boolean).map(esc).join(' &amp; ') || 'Happy Wedding';
    return `<g transform="translate(200 214)"><path d="M-96 6Q0-22 96 6L96 30Q0 2-96 30Z" fill="${c.b}" stroke="${kayuT}" stroke-width="2.500"/><path d="M-96 6Q0-22 96 6" stroke="${c.a}" stroke-width="4" fill="none"/><path d="M-96 6L-108 16L-96 24ZM96 6L108 16L96 24Z" fill="${c.a}"/><path id="jlbn" d="M-84 18Q0-6 84 18" fill="none"/><text font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="15" fill="${kayuT}" text-anchor="middle"><textPath href="#jlbn" startOffset="50%">${t}</textPath></text>${[-70, 70].map((x) => `<path d="M${x} 0L${x + 3} -8L${x + 6} 0L${x + 14} 3L${x + 6} 6L${x + 3} 14L${x} 6L${x - 8} 3Z" fill="${c.e}" class="dn-kl"/>`).join('')}</g>`;
  };
  const lengkung = (y, c) => { let o = `<g transform="translate(200 ${y})"><path d="M-62 40V-6Q-62-52 0-52Q62-52 62-6V40" stroke="#5E9A5E" stroke-width="6" fill="none" stroke-linecap="round" opacity=".95"/>`; for (let i = 0; i <= 15; i++) { const a = Math.PI * (i / 15), x = -62 * Math.cos(a), yy = -52 * Math.sin(a) + (i === 0 || i === 15 ? 0 : 0); o += `<circle cx="${x.toFixed(0)}" cy="${(yy + (1 - Math.sin(a)) * 0).toFixed(0)}" r="${i % 3 ? 4.200 : 5.800}" fill="${[c.e, c.a, '#FFFFFF'][i % 3]}" stroke="rgba(0,0,0,.14)" stroke-width=".6"/>`; } [-62, 62].forEach((x) => { for (let j = 0; j < 5; j++) o += `<circle cx="${x + (j % 2 ? 3 : -3)}" cy="${-4 + j * 9}" r="3.600" fill="${[c.a, '#FFFFFF', c.e][j % 3]}"/>`; }); return o + '</g>'; };

  function lapis(adegan, c, mm, st, nama) {
    const k = c.h3, kayuT = '#4A2E18', M = G.Dunia.mix;
    const kayu = M('#6B4423', c.h3, .22);
    const tema = (TEMA[adegan] || TEMA.taman);
    const lampu = [[154, 420], [246, 430], [160, 540], [262, 570], [158, 700], [246, 704]];
    let bawah = lengkung(452, c) + karpet(c) + pagar(24, 468, 3, c, kayu) + pagar(338, 586, 3, c, kayu) + pagar(30, 716, 3, c, kayu) + pagar(330, 726, 3, c, kayu);
    bawah += lampu.map(([x, y], i) => (i % 2 ? '' : pot(x - 14, y + 4, c, M(kayu, '#FFFFFF', .1)))).join('') + lampu.map(([x, y], i) => (i % 2 ? pot(x + 14, y + 4, c, M(kayu, '#FFFFFF', .1)) : '')).join('');
    bawah += kolam(338, 530, c, mm) + tema(52, 516, c, kayu) + tema(348, 704, c, kayu);
    bawah += kembar(100, 334, 1, c) + kembar(300, 334, 1, c);
    const atas = tirai(c) + melati(c, kayu) + taliLampu(352, 22, 14, c, mm, 3) + umbul(378, 26, 14, c) + taliLampu(398, 16, 10, c, mm, 7)
      + [[70, 358, c.e], [160, 366, c.a], [250, 366, c.e], [336, 358, c.a]].map(([x, y, f], i) => `<g transform="translate(${x} ${y + 12})">${G.Dunia.H.lentera(0, 0, .62, kayu, f)}</g>`).join('')
      + gapura(c, kayuT) + sorot(c, mm) + kembangApi(c, mm) + bannerNama(c, nama || [], kayuT) + lenteraTerbang(c, mm)
      + gugus(60, 300, c, 40) + gugus(340, 300, c, 40) + gugus(40, 740, c, 36) + gugus(362, 750, c, 36) + hatiTerbang(c) + konfeti(c) + melayang(c, mm);
    return { bawah, atas };
  }

  const kitir = (f) => `<svg viewBox="0 0 80 80" width="64" height="64" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round"><path d="M6 74V30C6 16 16 6 30 6H74"/><path d="M14 74V36C14 24 24 14 36 14H74" opacity=".5"/><path d="M22 22C34 22 36 34 28 38C20 42 14 34 20 28"/><path d="M40 10C44 18 52 18 56 12M10 40C18 44 18 52 12 56" /><circle cx="26" cy="28" r="2.400" fill="currentColor"/><circle cx="64" cy="10" r="2.600" fill="currentColor"/><circle cx="10" cy="64" r="2.600" fill="currentColor"/></svg>`;
  function sudut() { return `<div class="jl-sd" aria-hidden="true"><i class="a">${kitir()}</i><i class="b">${kitir()}</i><i class="c">${kitir()}</i><i class="d">${kitir()}</i></div>`; }

  G.Ornamen = { lapis, sudut, TEMA };
})(window);
