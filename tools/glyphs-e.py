"""NezhaIcons glyph set E: teknologi + alam (40 ikon).

Path stroke original di grid 24x24. Renderer menerapkan
fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round"
stroke-linejoin="round"; nilai di sini hanya atribut d.
"""

GLYPHS_E = {
    # --- Teknologi ---
    # Terminal kode: jendela, chevron prompt, garis perintah.
    'tech-code': 'M4 5h16v14H4zM7.5 9.5 10.5 12l-3 2.5M13 15h4',
    # Silinder basis data dua tingkat dengan titik status.
    'tech-database': 'M12 8.2c4.7 0 7.5-1.3 7.5-3S16.7 2.2 12 2.2 4.5 3.5 4.5 5.2 7.3 8.2 12 8.2ZM4.5 5.2v13.6c0 1.7 2.8 3 7.5 3s7.5-1.3 7.5-3V5.2M4.5 12c0 1.7 2.8 3 7.5 3s7.5-1.3 7.5-3M12 18.2h.01',
    # Tiga busur sinyal memancar ke titik penerima.
    'tech-wifi': 'M2.8 9.2a14 14 0 0 1 18.4 0M5.8 12.8a9.5 9.5 0 0 1 12.4 0M9 16.2a5 5 0 0 1 6 0M12 19.6h.01',
    # Baterai mengisi: badan, terminal, petir di tengah.
    'tech-battery': 'M3 8.5h15v7H3zM21 11v2M13.2 9.2l-2.6 3.3h1.9l-1.1 2.6 3.2-3.6h-2z',
    # Bola dunia dengan garis orbit dan satelit.
    'tech-globe': 'M12 19.5a7.5 7.5 0 1 0 0-15 7.5 7.5 0 0 0 0 15ZM4.5 12h15M12 4.5c2.2 2.2 3.3 4.7 3.3 7.5S14.2 17.3 12 19.5c-2.2-2.2-3.3-4.7-3.3-7.5S9.8 6.7 12 4.5ZM3 17.5c4.5 2.8 13.5 2.8 18 0M20.5 4.5h.01',
    # Awan dengan panah unggah.
    'tech-cloud': 'M7 19h10.5a4 4 0 0 0 .6-7.9A6.2 6.2 0 0 0 6.3 12 3.6 3.6 0 0 0 7 19ZM12 16.5v-5m0 0-2 2m2-2 2 2',
    # Dua unit server bertumpuk, lampu dan slot.
    'tech-server': 'M4 4h16v6H4zM4 14h16v6H4zM7 7h.01M7 17h.01M11 7h6M11 17h6',
    # Ponsel: takik atas, tombol home.
    'tech-mobile': 'M8 2.8h8a1.8 1.8 0 0 1 1.8 1.8v14.8A1.8 1.8 0 0 1 16 21.2H8a1.8 1.8 0 0 1-1.8-1.8V4.6A1.8 1.8 0 0 1 8 2.8ZM10.5 5.2h3M12 18.4h.01',
    # Laptop: layar berkamera dan alas melebar.
    'tech-laptop': 'M6 5h12v10H6zM3.5 18.5h17l-1.8-3.5H5.3zM12 8h.01M9.5 11.5h5',
    # Percikan AI besar dan kecil.
    'tech-ai': 'M11 3.5c.7 4.2 2.3 5.8 6.5 6.5-4.2.7-5.8 2.3-6.5 6.5-.7-4.2-2.3-5.8-6.5-6.5C8.7 9.3 10.3 7.7 11 3.5ZM18.5 15.5c.3 1.9 1.1 2.7 3 3-1.9.3-2.7 1.1-3 3-.3-1.9-1.1-2.7-3-3 1.9-.3 2.7-1.1 3-3ZM5.5 16.5h.01',
    # Robot: antena, telinga, mata, mulut, kaki.
    'tech-robot': 'M12 6V3.2M12 3.2h.01M6 9a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2zM3.5 11v4M20.5 11v4M9.2 11.5h.01M14.8 11.5h.01M9.5 15h5M9.5 18v2.5M14.5 18v2.5',
    # Chip: inti di dalam badan, tiga pin tiap sisi.
    'tech-chip': 'M8 8h8v8H8zM10.5 10.5h3v3h-3zM9.5 8V4M12 8V4M14.5 8V4M9.5 20v-4M12 20v-4M14.5 20v-4M8 9.5H4M8 12H4M8 14.5H4M20 9.5h-4M20 12h-4M20 14.5h-4',
    # Perisai keamanan dengan centang.
    'tech-security': 'M12 3 5 5.8V11c0 4.8 2.9 8 7 9.8 4.1-1.8 7-5 7-9.8V5.8zM9 11.8l2.2 2.2 4-4.2',
    # Gembok kata sandi: tiga titik tersembunyi.
    'tech-password': 'M6.5 10.5h11v9h-11zM9 10.5V7.8a3 3 0 0 1 6 0v2.7M9.2 15h.01M12 15h.01M14.8 15h.01',
    # QR: tiga penanda sudut dan modul data.
    'tech-qr': 'M4 4h6.5v6.5H4zM7.2 7.2h.01M13.5 4H20v6.5h-6.5zM16.8 7.2h.01M4 13.5h6.5V20H4zM7.2 16.8h.01M13.5 13.5H16V16h-2.5zM18.5 13.5H20M13.5 18.5V20h2M18 18h2v2',
    # Rune Bluetooth.
    'tech-bluetooth': 'M7 7.5 17 16.5l-5 4.5V3l5 4.5L7 16.5',
    # Trisula USB: panah atas, dua cabang berlingkaran.
    'tech-usb': 'M12 21V6M9.5 9.5 12 6l2.5 3.5M12 14H7.5V9.4M5.9 6.2h3.2v3.2H5.9zM12 17h4.5v-4.3M16.5 12.7a1.7 1.7 0 1 0 0-3.4 1.7 1.7 0 0 0 0 3.4Z',
    # Printer: kertas masuk di atas, hasil tercetak di bawah.
    'tech-printer': 'M7.5 8V3.5h9V8M4.5 8h15v7.5h-3M4.5 15.5h3M7.5 13h9v7.5h-9zM9.8 16.8h4.4M17.2 11h.01',
    # Papan ketik: baris tombol dan spasi.
    'tech-keyboard': 'M3 7h18v10H3zM6.5 10.2h.01M10 10.2h.01M13.5 10.2h.01M17 10.2h.01M6.5 13.2h.01M10 13.2h.01M13.5 13.2h.01M17 13.2h.01M9 15.4h6',
    # Tetikus berkabel dengan roda gulir.
    'tech-mouse': 'M12 21a6 6 0 0 1-6-6V9a6 6 0 0 1 12 0v6a6 6 0 0 1-6 6ZM12 6.5v4M12 3.2c.2-1.2 1.4-1.4 2.6-.8',
    # --- Alam ---
    # Daun dengan tulang daun bercabang dan tangkai.
    'nature-leaf': 'M20 4C11 4.5 5.5 9.5 5 18.5 13.5 18 19.5 12.5 20 4ZM5 18.5C7 13 11 9 16.5 6.5M5 18.5C4.2 19.8 3.6 20.4 3 21',
    # Matahari delapan sinar.
    'nature-sun': 'M12 16.2a4.2 4.2 0 1 0 0-8.4 4.2 4.2 0 0 0 0 8.4ZM12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7',
    # Bulan sabit dan bintang kecil.
    'nature-moon': 'M19.5 15.8A8.2 8.2 0 1 1 8.2 4.5a6.6 6.6 0 0 0 11.3 11.3ZM18.8 3.8l.6 1.7 1.7.6-1.7.6-.6 1.7-.6-1.7-1.7-.6 1.7-.6z',
    # Awan polos dua gundukan.
    'nature-cloud': 'M6.8 19h10.4a4.3 4.3 0 0 0 .7-8.5A6.8 6.8 0 0 0 5.6 11.2 3.8 3.8 0 0 0 6.8 19Z',
    # Awan hujan dengan tiga garis miring.
    'nature-rain': 'M6.8 14.5h10a3.9 3.9 0 0 0 .6-7.7A6.2 6.2 0 0 0 5.7 8.4 3.6 3.6 0 0 0 6.8 14.5ZM8 17.5l-1 3M12.5 17.5l-1 3M17 17.5l-1 3',
    # Pinus bertingkat dengan batang dan tanah.
    'nature-tree': 'M12 3 7 9.5h3L6 15h12l-4-5.5h3zM12 15v6M8.5 21h7',
    # Bunga lima kelopak melingkar, putik, tangkai.
    'nature-flower': 'M12 8.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM16.8 12a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM15 17.3a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM9 17.3a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM7.2 12a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM12 11h.01M12 17.5V21',
    # Dua puncak, garis salju, matahari kecil.
    'nature-mountain': 'M3 19 9.5 7l4 6 2.5-3.5L21 19zM7.7 10.2h3.6M18.5 6a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2Z',
    # Tiga baris ombak laut.
    'nature-sea': 'M3 8c2.5-2.2 5-2.2 7.5 0s5 2.2 7.5 0c1-.9 2-1.3 3-1.2M3 13c2.5-2.2 5-2.2 7.5 0s5 2.2 7.5 0c1-.9 2-1.3 3-1.2M3 18c2.5-2.2 5-2.2 7.5 0s5 2.2 7.5 0c1-.9 2-1.3 3-1.2',
    # Aliran sungai berkelok di antara tepiannya.
    'nature-river': 'M7 3c4 3-2 5.5 1.5 8.5S12 17 8.5 21M13 3c4 3-2 5.5 1.5 8.5S18 17 14.5 21M10.2 7.5c1 .7 2 .7 3 0M9.8 15.5c1 .7 2 .7 3 0',
    # Api dengan lidah api dalam.
    'nature-fire': 'M12 3c1 3.5 5.5 5.8 5.5 10.5a5.5 5.5 0 0 1-11 0C6.5 10 8.5 8 9.8 5.8c.3 1.7 1 2.8 2.2 3.7C11.8 7.2 11.8 5 12 3ZM12 20.5a3 3 0 0 1-3-3c0-1.8 1.5-2.8 3-4.5 1.5 1.7 3 2.7 3 4.5a3 3 0 0 1-3 3Z',
    # Keping salju enam lengan bercabang.
    'nature-snow': 'M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9M9.5 5 12 7.5 14.5 5M9.5 19 12 16.5l2.5 2.5M5.2 10.8l3.6-.3 1-3.4M18.8 13.2l-3.6.3-1 3.4M18.8 10.8l-3.6-.3-1-3.4M5.2 13.2l3.6.3 1 3.4',
    # Hembusan angin berpusar.
    'nature-wind': 'M3 8h10.5a3 3 0 1 0-3-3M2.5 12.5h15a3 3 0 1 1-3 3M3 17h7',
    # Bumi dengan gumpalan benua.
    'nature-earth': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18ZM7 6.5c2-1 4.5.5 4 2.5-.4 1.6-2.5 1.5-3.2 3-.6 1.3.8 2.5-.5 3.5M14.5 5.5c2.5.3 4 2 3.5 4-.4 1.7-2.8 1.2-3.8 2.5-.8 1 .5 2.8-1 3.8-1.3.9-3-.5-2.8-2',
    # Bintang lima sudut berpusat titik.
    'nature-star': 'm12 3.2 2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-3-5.4 3 1.1-6L3.2 9.6l6.1-.8zM12 12h.01',
    # Pelangi tiga lengkung di atas tanah.
    'nature-rainbow': 'M4 18a8 8 0 0 1 16 0M7 18a5 5 0 0 1 10 0M10 18a2 2 0 0 1 4 0M2.5 20.5h19',
    # Hutan: tiga pinus segitiga di satu tanah.
    'nature-forest': 'M12 3 8 13h8zM12 13v5M5 8 2.5 15h5zM5 15v3.5M19 8l-2.5 7h5zM19 15v3.5M3 20.5h18',
    # Pantai: payung berusuk di atas ombak.
    'nature-beach': 'M12 4a8 8 0 0 1 8 8H4a8 8 0 0 1 8-8ZM4 12c1.3-1.4 2.7-1.4 4 0 1.3-1.4 2.7-1.4 4 0 1.3-1.4 2.7-1.4 4 0 1.3-1.4 2.7-1.4 4 0M12 4C9.5 6.5 8.5 9 8.5 12M12 4c2.5 2.5 3.5 5 3.5 8M12 12v6.5a2 2 0 0 0 4 0M3 21c2.5-1.8 5-1.8 7.5 0s5 1.8 7.5 0c1-.7 2-1 3-.9',
    # Gunung berapi: kawah, asap, aliran lava.
    'nature-volcano': 'M8.5 9h7L21 20H3zM8.5 9c1.2 1.3 2.3 1.3 3.5 0 1.2 1.3 2.3 1.3 3.5 0M12 12.5 10.8 14.7h2.4L12 17.2M10.3 6c-1-1.2 1-1.8 0-3M14.2 6c-1-1.2 1-1.8 0-3',
    # Jejak kaki hewan: bantalan utama dan empat jari.
    'nature-animal': 'M5.8 11.6a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2ZM9.3 8.4a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2ZM14.7 8.4a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2ZM18.2 11.6a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2ZM12 13c3.4 0 5.8 2.4 5.8 4.9 0 2.1-1.7 3.4-3.7 3.4-1.2 0-1.4-.6-2.1-.6s-.9.6-2.1.6c-2 0-3.7-1.3-3.7-3.4C6.2 15.4 8.6 13 12 13Z',
}
