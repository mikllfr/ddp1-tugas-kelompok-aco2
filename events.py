
# ---------------------------------------------------------------
# Data kegiatan (dari 4 kartu di HTML)
# ---------------------------------------------------------------
CARDS = [
    {
        "id": 1, "cat": "kepanitiaan", "cat_label": "Kepanitiaan",
        "banner": "BEM UI", "icon": "local_fire_department",
        "g_from": "#0053db", "g_via": "#24293b", "glow": "rgba(195,192,255,.30)",
        "icon_color": "#c3c0ff", "icon_glow": "rgba(195,192,255,.6)",
        "badge_bg": "rgba(79,70,229,.25)", "badge_fg": "#c3c0ff", "dot": "#c3c0ff",
        "tag": "Organisasi Utama",
        "title": "Open Recruitment BEM UI 2026",
        "sub": "Bergabunglah bersama kami dalam membangun kampus yang lebih baik!",
        "date": "1 – 15 Mei 2025",
        "loc_icon": "location_on", "loc": "Universitas Indonesia",
        "elig_icon": "groups", "elig": "Terbuka untuk seluruh mahasiswa UI",
        "about": (
            "BEM UI membuka kesempatan bagi seluruh mahasiswa untuk bergabung dalam "
            "kepanitiaan Open Recruitment 2025. Dalam kepanitiaan ini, kamu akan belajar, "
            "berkolaborasi, dan berkontribusi untuk lingkungan kampus yang lebih baik."
        ),
        "pill1": ("timer", "Sisa 6 hari pendaftaran"),
        "pill2": ("psychology", "12 Divisi Pilihan"),
        "cal_dates": "20250501/20250516",
        "url": "https://forms.gle/bem-ui-oprec-2026",
    },
    {
        "id": 2, "cat": "beasiswa", "cat_label": "Beasiswa",
        "banner": "Green Impact", "icon": "eco",
        "g_from": "#064e3b", "g_via": "#065f46", "glow": "rgba(255,255,255,.10)",
        "icon_color": "#ffffff", "icon_glow": "rgba(52,211,153,.5)",
        "badge_bg": "rgba(2,44,34,.6)", "badge_fg": "#6ee7b7", "dot": "#34d399",
        "tag": "Pendanaan Penuh",
        "title": "Green Impact Scholarship 2025",
        "sub": "Beasiswa untuk mahasiswa berprestasi yang peduli lingkungan.",
        "date": "5 Mei – 30 Juni 2025",
        "loc_icon": "location_on", "loc": "Universitas Indonesia",
        "elig_icon": "school", "elig": "Mahasiswa aktif S1",
        "about": (
            "Green Impact Scholarship 2025 didedikasikan untuk mahasiswa S1 yang memiliki "
            "inisiatif nyata di bidang kelestarian lingkungan dan keberlanjutan. Program ini "
            "menyediakan dana pendidikan penuh, bimbingan proyek hijau terapan, serta "
            "kesempatan networking dengan organisasi lingkungan global."
        ),
        "pill1": ("timer", "Tenggat 30 Juni 2025"),
        "pill2": ("public", "Proyek Hijau Berkelanjutan"),
        "cal_dates": "20250505/20250701",
        "url": "https://forms.gle/green-impact-scholarship-2025",
    },
    {
        "id": 3, "cat": "lomba", "cat_label": "Lomba",
        "banner": "TechNova", "icon": "military_tech",
        "g_from": "#4c1d95", "g_via": "#581c87", "glow": "rgba(255,255,255,.10)",
        "icon_color": "#fbbf24", "icon_glow": "rgba(251,191,36,.5)",
        "badge_bg": "rgba(59,7,100,.6)", "badge_fg": "#d8b4fe", "dot": "#b4c5ff",
        "tag": "Hadiah IDR 50.000.000",
        "title": "TechNova Innovation Challenge 2025",
        "sub": "Lomba inovasi teknologi untuk generasi muda Indonesia.",
        "date": "10 Mei – 20 Juli 2025",
        "loc_icon": "devices", "loc": "Online & Offline",
        "elig_icon": "school", "elig": "Pelajar & Mahasiswa",
        "about": (
            "TechNova Innovation Challenge mengundang tim mahasiswa dan pelajar se-Indonesia "
            "untuk merancang solusi digital berbasis AI, IoT, atau Cloud Computing. Hadirkan "
            "inovasi nyata untuk menjawab tantangan industri dan komunitas lokal."
        ),
        "pill1": ("timer", "Sisa 24 hari pendaftaran"),
        "pill2": ("military_tech", "Total Hadiah 50 Juta IDR"),
        "cal_dates": "20250510/20250721",
        "url": "https://forms.gle/technova-challenge-2025",
    },
    {
        "id": 4, "cat": "magang", "cat_label": "Magang",
        "banner": "GoTo Group", "icon": "terminal",
        "g_from": "#0c4a6e", "g_via": "#0369a1", "glow": "rgba(255,255,255,.10)",
        "icon_color": "#38bdf8", "icon_glow": "rgba(56,189,248,.5)",
        "badge_bg": "rgba(8,51,68,.6)", "badge_fg": "#67e8f9", "dot": "#22d3ee",
        "tag": "Uang Saku & Konversi SKS",
        "title": "Software Engineer Intern – GoTo Financial 2025",
        "sub": "Kembangkan sistem pembayaran digital berskala nasional bersama tech lead industri terkemuka.",
        "date": "15 Mei – 30 Juli 2025",
        "loc_icon": "domain", "loc": "Hybrid (Jakarta & Remote)",
        "elig_icon": "code", "elig": "Mahasiswa CS, IT, atau Terkait",
        "about": (
            "Program magang berbayar 6 bulan untuk mahasiswa tingkat akhir atau baru lulus. "
            "Kamu akan langsung berkontribusi pada pengembangan arsitektur microservices GoPay "
            "dan ekosistem fintech GoTo dengan mentoring intensif 1-on-1 bersama principal engineer."
        ),
        "pill1": ("timer", "Tenggat 20 Mei 2025"),
        "pill2": ("payments", "Paid Internship & Health Benefit"),
        "cal_dates": "20250515/20250731",
        "url": "https://careers.gotocompany.com/intern-2025",
    },
]

CATEGORIES = [
    ("all", "group", "Semua"),
    ("kepanitiaan", "badge", "Kepanitiaan"),
    ("beasiswa", "school", "Beasiswa"),
    ("lomba", "emoji_events", "Lomba"),
    ("magang", "work", "Magang"),
]
CAT_FORMAT = {k: f":material/{icon}: {label}" for k, icon, label in CATEGORIES}

