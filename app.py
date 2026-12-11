from urllib.parse import quote
from flask import Flask, render_template_string, request

app = Flask(__name__)

BRAND_NAME = "Azmi Beras Sejahtera"
PHONE_NUMBER = "085759597950"
WA_NUMBER = "6285759597950"

PRODUCTS = [
    {
        "name": "Beras Super",
        "tag": "Kualitas Unggul",
        "price": 14000,
        "desc": "Butiran pilihan berkualitas tinggi, bersih, dan pulen untuk kebutuhan harian maupun usaha.",
        "badge_color": "#16a34a",
    },
    {
        "name": "Beras Wangi",
        "tag": "Aroma Khas",
        "price": 13500,
        "desc": "Memiliki aroma wangi khas yang menggugah selera dengan tekstur nasi yang enak disantap.",
        "badge_color": "#ca8a04",
    },
    {
        "name": "Beras Campuran",
        "tag": "Pilihan Ekonomis",
        "price": 13000,
        "desc": "Harga terjangkau dan seimbang untuk kebutuhan rumah tangga, warung makan, maupun grosir.",
        "badge_color": "#0284c7",
    },
]

MILLING_SERVICES = [
    {
        "title": "Jasa Penggilingan Padi / Gabah",
        "rate": "Rp 700 / kg",
        "detail": "Layanan penggilingan gabah/padi menjadi beras dengan proses rapi dan terawat.",
    },
    {
        "title": "Ongkos Pengantaran Penggilingan",
        "rate": "Rp 300 / kg",
        "detail": "Tarif pengantaran hasil/layanan penggilingan per kilogram.",
    },
    {
        "title": "Huut Besar",
        "rate": "Rp 3.000 / karung",
        "detail": "Layanan huut besar dengan tarif per karung.",
    },
    {
        "title": "Huut Kecil",
        "rate": "Rp 3.000 / kg",
        "detail": "Layanan huut kecil dengan tarif per kilogram.",
    },
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{ brand_name }} — Jual Beli Beras & Jasa Penggilingan Padi</title>
  <style>
    :root {
      --bg: #f6f8f4;
      --surface: #ffffff;
      --primary: #14532d;
      --primary-light: #16a34a;
      --text: #1e293b;
      --muted: #64748b;
      --border: #e2e8f0;
      --shadow: 0 10px 30px rgba(20, 83, 45, 0.08);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Segoe UI', Roboto, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
    }
    a { text-decoration: none; color: inherit; }

    header {
      position: sticky; top: 0; z-index: 50;
      background: rgba(255, 255, 255, 0.94);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid var(--border);
    }
    .nav {
      max-width: 1120px; margin: auto; padding: 14px 20px;
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
      flex-wrap: wrap;
    }
    .brand {
      display: flex; align-items: center; gap: 10px;
      font-weight: 800; font-size: 1.15rem; color: var(--primary);
    }
    .brand-icon {
      width: 38px; height: 38px; border-radius: 10px;
      background: linear-gradient(135deg, var(--primary), var(--primary-light));
      color: #fff; display: grid; place-items: center; font-size: 1.2rem;
    }
    .nav-links { display: flex; gap: 18px; font-size: 0.92rem; font-weight: 600; color: var(--muted); }
    .nav-links a:hover { color: var(--primary); }
    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 8px;
      padding: 11px 18px; border-radius: 10px; font-weight: 700; font-size: 0.92rem;
      cursor: pointer; border: none; transition: transform 0.15s ease, opacity 0.15s ease;
    }
    .btn:hover { transform: translateY(-1px); opacity: 0.95; }
    .btn-primary { background: var(--primary); color: #fff; }
    .btn-wa { background: #16a34a; color: #fff; }
    .btn-outline { background: #fff; color: var(--primary); border: 1.5px solid var(--primary); }

    .hero {
      background: linear-gradient(135deg, #0f3d21 0%, #166534 55%, #3f6212 100%);
      color: #fff; padding: 52px 20px;
    }
    .hero-inner {
      max-width: 1120px; margin: auto;
      display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 28px; align-items: center;
    }
    .pill {
      display: inline-block; background: rgba(255,255,255,0.14);
      border: 1px solid rgba(255,255,255,0.25);
      padding: 6px 14px; border-radius: 999px; font-size: 0.82rem; font-weight: 600;
      margin-bottom: 14px;
    }
    .hero h1 { font-size: clamp(1.9rem, 4vw, 2.75rem); line-height: 1.18; margin-bottom: 14px; }
    .hero p { color: #dcfce7; font-size: 1rem; margin-bottom: 22px; }
    .hero-actions { display: flex; flex-wrap: wrap; gap: 12px; }
    .hero-card {
      background: rgba(255,255,255,0.1);
      border: 1px solid rgba(255,255,255,0.2);
      border-radius: 18px; padding: 22px; backdrop-filter: blur(6px);
    }

    section { max-width: 1120px; margin: auto; padding: 48px 20px; }
    .sec-head { margin-bottom: 24px; }
    .sec-head span { color: var(--primary-light); font-weight: 700; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.06em; }
    .sec-head h2 { font-size: 1.7rem; color: var(--primary); margin-top: 4px; }
    .sec-head p { color: var(--muted); max-width: 660px; margin-top: 6px; }

    .grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; }
    .grid-4 { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 20px; }
    .card {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 16px; padding: 20px; box-shadow: var(--shadow);
      display: flex; flex-direction: column; justify-content: space-between;
    }
    .badge {
      display: inline-block; color: #fff; font-size: 0.75rem; font-weight: 700;
      padding: 4px 10px; border-radius: 999px; margin-bottom: 10px; width: fit-content;
    }
    .card h3 { font-size: 1.15rem; margin-bottom: 8px; color: #0f172a; }
    .card p { color: var(--muted); font-size: 0.9rem; margin-bottom: 14px; }
    .price { font-size: 1.25rem; font-weight: 800; color: var(--primary); margin-bottom: 14px; }
    .price small { font-size: 0.82rem; font-weight: 600; color: var(--muted); }

    .split { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 24px; }
    .panel {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 18px; padding: 24px; box-shadow: var(--shadow);
    }
    label { display: block; font-size: 0.88rem; font-weight: 700; margin: 12px 0 6px; color: #334155; }
    input, select, textarea {
      width: 100%; padding: 11px 13px; border-radius: 10px;
      border: 1px solid #cbd5e1; font-size: 0.95rem; font-family: inherit;
    }
    input:focus, select:focus, textarea:focus {
      outline: none; border-color: var(--primary-light);
    }
    .result-box {
      margin-top: 16px; padding: 16px; border-radius: 12px;
      background: #f0fdf4; border: 1px solid #bbf7d0;
    }
    .result-box strong { font-size: 1.25rem; color: var(--primary); display: block; }
    .alert {
      background: #dcfce7; border: 1px solid #86efac; color: #14532d;
      padding: 14px 16px; border-radius: 12px; margin-bottom: 16px; font-weight: 600;
    }

    /* Tombol WA Mengambang */
    .wa-float {
      position: fixed; right: 18px; bottom: 18px; z-index: 60;
      background: #16a34a; color: #fff; padding: 12px 16px;
      border-radius: 999px; font-weight: 700; font-size: 0.9rem;
      box-shadow: 0 10px 24px rgba(22, 163, 74, 0.35);
      display: inline-flex; align-items: center; gap: 8px;
    }

    footer {
      background: #0f172a; color: #cbd5e1; padding: 34px 20px; margin-top: 20px;
    }
    .foot-inner {
      max-width: 1120px; margin: auto;
      display: flex; flex-wrap: wrap; justify-content: space-between; gap: 20px;
    }
    footer strong { color: #fff; font-size: 1.05rem; }
  </style>
</head>
<body>

  <header>
    <div class="nav">
      <a href="#" class="brand">
        <div class="brand-icon">🌾</div>
        <span>{{ brand_name }}</span>
      </a>
      <nav class="nav-links">
        <a href="#beras">Jual Beras</a>
        <a href="#giling">Penggilingan &amp; Huut</a>
        <a href="#kalkulator">Kalkulator</a>
        <a href="#pesan">Pesan</a>
      </nav>
      <a href="https://wa.me/{{ wa_number }}?text=Halo%20{{ brand_name | urlencode }},%20saya%20ingin%20menghubungi%20{{ phone_number }}." target="_blank" class="btn btn-wa">💬 WA {{ phone_number }}</a>
    </div>
  </header>

  <section class="hero">
    <div class="hero-inner">
      <div>
        <div class="pill">🌾 Jual Beli Beras • Penggilingan Padi &amp; Huut</div>
        <h1>{{ brand_name }}</h1>
        <p>
          Menyediakan 3 pilihan beras berkualitas (Beras Super, Beras Wangi, dan Beras Campuran)
          serta jasa penggilingan padi, ongkos antar, dan layanan huut besar maupun huut kecil.
        </p>
        <div class="hero-actions">
          <a href="https://wa.me/{{ wa_number }}?text=Halo%20{{ brand_name | urlencode }},%20saya%20ingin%20memesan%20beras%20/%20jasa%20penggilingan." target="_blank" class="btn btn-wa">💬 Chat WA Langsung</a>
          <a href="#kalkulator" class="btn btn-outline">🧮 Hitung Biaya</a>
        </div>
      </div>
      <div class="hero-card">
        <h3>Kontak &amp; Pemesanan Langsung</h3>
        <p style="margin-top:8px; margin-bottom:14px; color:#e2e8f0; font-size:0.93rem;">
          Hubungi <strong>{{ brand_name }}</strong> di nomor <strong>{{ phone_number }}</strong> untuk pemesanan beras, jadwal giling, atau layanan huut.
        </p>
        <a href="https://wa.me/{{ wa_number }}?text=Halo%20{{ brand_name | urlencode }},%20saya%20ingin%20bertanya%20mengenai%20harga%20beras%20dan%20jasa%20penggilingan." target="_blank" class="btn btn-wa" style="width:100%;">
          Buka WhatsApp {{ phone_number }}
        </a>
      </div>
    </div>
  </section>

  <section id="beras">
    <div class="sec-head">
      <span>Daftar Harga Beras</span>
      <h2>Jual Beli Beras (3 Jenis)</h2>
      <p>Harga per kilogram sesuai daftar resmi {{ brand_name }}.</p>
    </div>
    <div class="grid-3">
      {% for item in products %}
      <div class="card">
        <div>
          <span class="badge" style="background: {{ item.badge_color }}">{{ item.tag }}</span>
          <h3>{{ item.name }}</h3>
          <p>{{ item.desc }}</p>
        </div>
        <div>
          <div class="price">Rp {{ "{:,}".format(item.price).replace(",", ".") }} <small>/ kg</small></div>
          <a href="https://wa.me/{{ wa_number }}?text=Halo%20{{ brand_name | urlencode }},%20saya%20mau%20pesan%20{{ item.name | urlencode }}." target="_blank" class="btn btn-wa" style="width:100%;">
            Pesan {{ item.name }} via WA
          </a>
        </div>
      </div>
      {% endfor %}
    </div>
  </section>

  <section id="giling">
    <div class="sec-head">
      <span>Tarif Jasa &amp; Layanan</span>
      <h2>Penggilingan Padi, Ongkos Antar &amp; Huut</h2>
      <p>Rincian tarif jasa penggilingan, pengantaran penggilingan, huut besar, dan huut kecil.</p>
    </div>
    <div class="grid-4">
      {% for svc in services %}
      <div class="card">
        <div>
          <h3>{{ svc.title }}</h3>
          <p>{{ svc.detail }}</p>
        </div>
        <div class="price" style="margin-bottom:0;">{{ svc.rate }}</div>
      </div>
      {% endfor %}
    </div>
  </section>

  <section id="kalkulator">
    <div class="sec-head">
      <span>Kalkulator Otomatis</span>
      <h2>Hitung Biaya Penggilingan &amp; Pembelian Beras</h2>
      <p>Masukkan jumlah kilogram atau karung untuk melihat estimasi biaya lalu kirim hasilnya ke WhatsApp.</p>
    </div>
    <div class="split">
      <div class="panel">
        <h3>⚙️ Kalkulator Penggilingan &amp; Huut</h3>

        <label for="beratGiling">Berat Padi / Gabah / Huut Kecil (kg)</label>
        <input type="number" id="beratGiling" value="100" min="0" step="1" oninput="hitungGiling()" />

        <label for="jumlahKarung">Jumlah Huut Besar (karung)</label>
        <input type="number" id="jumlahKarung" value="1" min="0" step="1" oninput="hitungGiling()" />

        <label style="display:flex; align-items:center; gap:8px; font-weight:600; margin-top:14px;">
          <input type="checkbox" id="pakaiGiling" checked onchange="hitungGiling()" style="width:auto;" />
          Jasa Penggilingan Padi/Gabah (Rp 700 / kg)
        </label>

        <label style="display:flex; align-items:center; gap:8px; font-weight:600; margin-top:8px;">
          <input type="checkbox" id="pakaiAntar" checked onchange="hitungGiling()" style="width:auto;" />
          Ongkos Pengantaran Penggilingan (Rp 300 / kg)
        </label>

        <label style="display:flex; align-items:center; gap:8px; font-weight:600; margin-top:8px;">
          <input type="checkbox" id="pakaiHuutKecil" onchange="hitungGiling()" style="width:auto;" />
          Huut Kecil (Rp 3.000 / kg)
        </label>

        <label style="display:flex; align-items:center; gap:8px; font-weight:600; margin-top:8px;">
          <input type="checkbox" id="pakaiHuutBesar" onchange="hitungGiling()" style="width:auto;" />
          Huut Besar (Rp 3.000 / karung)
        </label>

        <div class="result-box">
          <small style="color:#475569;">Total Estimasi Biaya Jasa:</small>
          <strong id="hasilGiling">Rp 100.000</strong>
          <small id="rincianGiling" style="color:#15803d;">Giling: Rp 70.000 + Antar: Rp 30.000</small>
        </div>

        <a id="waLinkGiling" href="#" target="_blank" class="btn btn-wa" style="width:100%; margin-top:14px;">
          💬 Kirim Estimasi Giling ke WA
        </a>
      </div>

      <div class="panel">
        <h3>🛒 Kalkulator Pembelian Beras</h3>

        <label for="jenisBeras">Pilih Jenis Beras</label>
        <select id="jenisBeras" onchange="hitungBeras()">
          {% for item in products %}
          <option value="{{ item.price }}" data-nama="{{ item.name }}">{{ item.name }} (Rp {{ "{:,}".format(item.price).replace(",", ".") }} / kg)</option>
          {% endfor %}
        </select>

        <label for="beratBeras">Jumlah Beras (kg)</label>
        <input type="number" id="beratBeras" value="10" min="1" step="1" oninput="hitungBeras()" />

        <div class="result-box">
          <small style="color:#475569;">Total Harga Beras:</small>
          <strong id="hasilBeras">Rp 140.000</strong>
          <small style="color:#475569;">Langsung terhubung ke kontak {{ phone_number }} untuk konfirmasi stok.</small>
        </div>

        <a id="waLinkBeras" href="#" target="_blank" class="btn btn-wa" style="width:100%; margin-top:14px;">
          💬 Pesan Beras Ini ke WA
        </a>
      </div>
    </div>
  </section>

  <section id="pesan">
    <div class="sec-head">
      <span>Pemesanan</span>
      <h2>Hubungi {{ brand_name }}</h2>
      <p>Isi form di bawah untuk langsung menuju ke WhatsApp <strong>{{ phone_number }}</strong> dengan pesan otomatis.</p>
    </div>
    <div class="split">
      <div class="panel">
        {% if submitted_msg %}
        <div class="alert">
          {{ submitted_msg }}
          {% if wa_redirect_url %}
          <div style="margin-top:10px;">
            <a href="{{ wa_redirect_url }}" target="_blank" class="btn btn-wa">💬 Buka WhatsApp Sekarang</a>
          </div>
          {% endif %}
        </div>
        {% endif %}
        <form method="POST" action="#pesan" onsubmit="kirimLangsungWA(event)">
          <label for="nama">Nama</label>
          <input type="text" id="nama" name="nama" placeholder="Nama Anda" required />

          <label for="keperluan">Layanan / Produk</label>
          <select id="keperluan" name="keperluan">
            <option value="Beras Super (Rp 14.000/kg)">Beras Super (Rp 14.000/kg)</option>
            <option value="Beras Wangi (Rp 13.500/kg)">Beras Wangi (Rp 13.500/kg)</option>
            <option value="Beras Campuran (Rp 13.000/kg)">Beras Campuran (Rp 13.000/kg)</option>
            <option value="Jasa Penggilingan Padi/Gabah (Rp 700/kg)">Jasa Penggilingan Padi/Gabah (Rp 700/kg)</option>
            <option value="Ongkos Pengantaran Penggilingan (Rp 300/kg)">Ongkos Pengantaran Penggilingan (Rp 300/kg)</option>
            <option value="Huut Besar (Rp 3.000/karung)">Huut Besar (Rp 3.000/karung)</option>
            <option value="Huut Kecil (Rp 3.000/kg)">Huut Kecil (Rp 3.000/kg)</option>
          </select>

          <label for="catatan">Jumlah (kg / karung) &amp; Catatan</label>
          <textarea id="catatan" name="catatan" rows="3" placeholder="Contoh: Pesan Beras Super 20 kg atau Giling 100 kg + antar..." required></textarea>

          <button type="submit" class="btn btn-wa" style="width:100%; margin-top:16px;">
            💬 Kirim &amp; Buka WhatsApp Sekarang
          </button>
        </form>
      </div>

      <div class="panel">
        <h3>Kontak Resmi</h3>
        <div style="margin-top:14px; display:grid; gap:12px;">
          <div style="padding:14px; border-radius:12px; background:#f8fafc; border:1px solid var(--border);">
            <strong>Nama Usaha:</strong><br />{{ brand_name }}
          </div>
          <div style="padding:14px; border-radius:12px; background:#f8fafc; border:1px solid var(--border);">
            <strong>No. Telepon / WhatsApp:</strong><br />{{ phone_number }}
          </div>
        </div>
        <div style="margin-top:20px; display:flex; flex-wrap:wrap; gap:10px;">
          <a href="tel:{{ phone_number }}" class="btn btn-primary">📞 Telepon {{ phone_number }}</a>
          <a href="https://wa.me/{{ wa_number }}?text=Halo%20{{ brand_name | urlencode }},%20saya%20ingin%20memesan." target="_blank" class="btn btn-wa">💬 Chat WhatsApp</a>
        </div>
      </div>
    </div>
  </section>

  <a href="https://wa.me/{{ wa_number }}?text=Halo%20{{ brand_name | urlencode }},%20saya%20ingin%20bertanya." target="_blank" class="wa-float">
    💬 WA {{ phone_number }}
  </a>

  <footer>
    <div class="foot-inner">
      <div>
        <strong>{{ brand_name }}</strong><br />
        <span>Jual Beli Beras • Jasa Penggilingan Padi • Huut Besar &amp; Kecil</span>
      </div>
      <div>
        <strong>Telp/WA: {{ phone_number }}</strong><br />
        <span>&copy; 2026 {{ brand_name }}</span>
      </div>
    </div>
  </footer>

  <script>
    const WA_NUM = "{{ wa_number }}";
    const BRAND = "{{ brand_name }}";

    function formatRupiah(angka) {
      return "Rp " + Math.round(angka).toLocaleString("id-ID");
    }

    function buatLinkWA(pesan) {
      return "https://wa.me/" + WA_NUM + "?text=" + encodeURIComponent(pesan);
    }

    function hitungGiling() {
      const kg = parseFloat(document.getElementById("beratGiling").value) || 0;
      const karung = parseFloat(document.getElementById("jumlahKarung").value) || 0;

      const biayaGiling = document.getElementById("pakaiGiling").checked ? kg * 700 : 0;
      const biayaAntar = document.getElementById("pakaiAntar").checked ? kg * 300 : 0;
      const biayaHuutKecil = document.getElementById("pakaiHuutKecil").checked ? kg * 3000 : 0;
      const biayaHuutBesar = document.getElementById("pakaiHuutBesar").checked ? karung * 3000 : 0;

      const total = biayaGiling + biayaAntar + biayaHuutKecil + biayaHuutBesar;
      document.getElementById("hasilGiling").innerText = formatRupiah(total);

      let parts = [];
      if (biayaGiling > 0) parts.push("Giling: " + formatRupiah(biayaGiling));
      if (biayaAntar > 0) parts.push("Antar: " + formatRupiah(biayaAntar));
      if (biayaHuutKecil > 0) parts.push("Huut Kecil: " + formatRupiah(biayaHuutKecil));
      if (biayaHuutBesar > 0) parts.push("Huut Besar: " + formatRupiah(biayaHuutBesar));

      const rincianText = parts.length > 0 ? parts.join(" + ") : "Pilih layanan untuk melihat rincian";
      document.getElementById("rincianGiling").innerText = rincianText;

      const pesanWA =
        "Halo " + BRAND + ", saya mau tanya/pesan layanan penggilingan:\n" +
        "- Berat: " + kg + " kg\n" +
        "- Huut Besar: " + karung + " karung\n" +
        "- Rincian: " + rincianText + "\n" +
        "- Estimasi Total: " + formatRupiah(total);
      document.getElementById("waLinkGiling").href = buatLinkWA(pesanWA);
    }

    function hitungBeras() {
      const selectEl = document.getElementById("jenisBeras");
      const harga = parseFloat(selectEl.value) || 0;
      const namaBeras = selectEl.options[selectEl.selectedIndex].getAttribute("data-nama");
      const kg = parseFloat(document.getElementById("beratBeras").value) || 0;
      const total = harga * kg;

      document.getElementById("hasilBeras").innerText = formatRupiah(total);

      const pesanWA =
        "Halo " + BRAND + ", saya mau pesan beras:\n" +
        "- Jenis: " + namaBeras + "\n" +
        "- Jumlah: " + kg + " kg\n" +
        "- Estimasi Total: " + formatRupiah(total);
      document.getElementById("waLinkBeras").href = buatLinkWA(pesanWA);
    }

    function kirimLangsungWA(event) {
      event.preventDefault();
      const nama = document.getElementById("nama").value.trim();
      const keperluan = document.getElementById("keperluan").value.trim();
      const catatan = document.getElementById("catatan").value.trim();

      const pesan =
        "Halo " + BRAND + ", saya *{{ brand_name }}* pelanggan atas nama *" + nama + "*.\n" +
        "Keperluan: " + keperluan + "\n" +
        "Catatan: " + catatan;
      const pesanBersih = pesan.replace("*" + BRAND + "* pelanggan atas nama ", "");
      window.open(buatLinkWA(pesanBersih), "_blank");
    }

    hitungGiling();
    hitungBeras();
  </script>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    submitted_msg = None
    wa_redirect_url = None
    if request.method == "POST":
        nama = request.form.get("nama", "").strip()
        keperluan = request.form.get("keperluan", "").strip()
        catatan = request.form.get("catatan", "").strip()
        teks_wa = (
            f"Halo {BRAND_NAME}, saya {nama}.\n"
            f"Keperluan: {keperluan}\n"
            f"Catatan: {catatan}"
        )
        wa_redirect_url = f"https://wa.me/{WA_NUMBER}?text={quote(teks_wa)}"
        submitted_msg = (
            f"Terima kasih, {nama}! Detail pesanan ({keperluan} — {catatan}) siap dikirim ke WA {PHONE_NUMBER}."
        )
    return render_template_string(
        HTML_TEMPLATE,
        brand_name=BRAND_NAME,
        phone_number=PHONE_NUMBER,
        wa_number=WA_NUMBER,
        products=PRODUCTS,
        services=MILLING_SERVICES,
        submitted_msg=submitted_msg,
        wa_redirect_url=wa_redirect_url,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)