# What Your Thought

Skill untuk mengubah pikiran mentah, ide acak, atau kebutuhan yang belum jelas menjadi **super prompt yang siap dikerjakan oleh AI/agent**. Skill ini memandu percakapan dengan tepat lima pertanyaan, menyusun konteks dan batasan, lalu langsung melanjutkan pekerjaan berdasarkan prompt final.

## Isi repo

- [`skills/what-your-thought/SKILL.md`](skills/what-your-thought/SKILL.md) — definisi skill dan alur agent.
- [`skills/what-your-thought/skill.json`](skills/what-your-thought/skill.json) — metadata JSON opsional untuk tooling; bukan format wajib universal.
- [`skills/what-your-thought/skill.yaml`](skills/what-your-thought/skill.yaml) — metadata untuk Muse agar skill ditemukan lewat pencarian skill.
- [`LICENSE`](LICENSE) — lisensi MIT.
- [`skills/what-your-thought/references/github-skill-discovery.md`](skills/what-your-thought/references/github-skill-discovery.md) — pencarian skill GitHub, rekomendasi awal, approval 60 detik, dan aturan instalasi aman.
- [`examples/`](examples/) — contoh input dan hasil.

## Cara memasang

Dari root repo, jalankan Python 3:

```bash
# Pasang untuk user saat ini di lokasi skill Claude Code, Codex, OpenCode, Hermes, dan Muse
python3 skills/install.py

# Pasang hanya untuk satu agent
python3 skills/install.py --agent claude
python3 skills/install.py --agent codex
python3 skills/install.py --agent opencode
python3 skills/install.py --agent hermes
python3 skills/install.py --agent muse

# Pasang di project saat ini, bukan direktori user
python3 skills/install.py --scope project

# Perbarui instalasi yang sudah ada
python3 skills/install.py --agent all --force
```

Installer menyalin folder skill lengkap ke direktori konvensional: Claude Code `~/.claude/skills/`, Codex `~/.agents/skills/`, OpenCode `~/.config/opencode/skill/`, Hermes `~/.hermes/skills/`, dan Muse `~/workspace/custom-skills/`. Untuk project-scope, direktori target adalah `.claude/skills/`, `.agents/skills/`, `.opencode/skill/`, `.hermes/skills/`, dan `workspace/custom-skills/` di direktori kerja saat ini. Jalankan dengan `--help` untuk opsi.

Skill memakai `SKILL.md` sebagai instruksi utama, format Agent Skills yang diadopsi oleh sejumlah agent. Ini memberi satu paket instruksi lintas-agent, tetapi bukan jaminan bahwa setiap produk/versi memuatnya otomatis atau bahwa nama pemanggilannya sama. Ikuti juga dokumentasi agent yang kamu gunakan; beberapa mungkin membutuhkan pengaktifan/restart atau konfigurasi tambahan. File `skill.json` hanya metadata opsional buatan repo ini—bukan format universal dan biasanya tidak dibaca otomatis.

Skill ini tidak bergantung pada skill eksternal. Humanizer dan anti-slop sudah menjadi bagian dari instruksi: hasil harus spesifik, alami, ringkas, tidak mengada-ada, dan bebas jargon atau kalimat pengisi. Setelah super prompt disusun, skill mencari kandidat skill GitHub yang relevan, memverifikasi repo dan instruksi yang tersedia, lalu menambahkan kandidat yang cocok sebagai opsi bersyarat di prompt. Instalasi selalu opsional dan memerlukan persetujuan eksplisit untuk skill serta scope yang disebutkan. Batas persetujuan default 60 detik; jika runtime tidak dapat mengukur timer dengan andal, skill tidak menunggu atau mengklaim approval kedaluwarsa—ia lanjut tanpa instalasi.

Kandidat awal yang harus dicek ulang saat digunakan: [`obra/superpowers`](https://github.com/obra/superpowers) untuk workflow pengembangan software dan [`miqdadbadjuber/anti-slop`](https://github.com/miqdadbadjuber/anti-slop) untuk mengurangi hasil AI generik, terutama UI/teks/kode. Ini hanya titik awal, bukan dependency otomatis; istilah seperti “anti0slop” tetap perlu dicari persis agar tidak salah mengira repo.

## Alur singkat

1. Pengguna menyampaikan pikiran mentah (boleh berantakan atau belum lengkap).
2. Agent mengajukan **lima pertanyaan** dalam satu giliran.
3. Setelah jawaban masuk, agent merangkum maksud dan membuat super prompt.
4. Agent langsung mengerjakan pokok bahasan berdasarkan super prompt itu; bukan berhenti di prompt saja.

Lima pertanyaan adalah kerangka umum, bukan formulir kaku. Agent menyesuaikan bahasa dan fokus pertanyaan dengan konteks. Jika jawaban tidak diketahui, agent boleh membuat asumsi berisiko rendah, menyatakannya secara singkat, dan tetap melanjutkan. Untuk tindakan berisiko tinggi atau berdampak eksternal, agent tetap wajib meminta konfirmasi sesuai kebijakan dan kemampuan platform.
