from datetime import datetime
from django.core.management.base import BaseCommand
from django.utils import timezone
from web.models import Agenda, Berita, Layanan, Pengurus, Profil, Tautan

class Command(BaseCommand):
    help = "Isi data awal. Lengkapi hanya dengan data riil yang bersumber."

    def handle(self, *args, **kwargs):
        visi = "Islami, Unggul, Berbudaya dan Berkemajuan"
        misi = "\n".join([
            "Melaksanakan pembinaan dan peningkatan kegiatan keagamaan terutama membaca Al-Qur'an sebelum dan sesudah KBM, Tahfidzul Qur'an, Sholat Dhuha serta Sholat Dzuhur berjamaah di sekolah.",
            "Melaksanakan pembinaan dan melatih siswa berkarakter, berbudi pekerti luhur serta berakhlak mulia dengan berlandaskan keimanan kepada Allah SWT.",
            "Melaksanakan kegiatan pembelajaran dan bimbingan secara kontinyu, efektif dan efisien.",
            "Menciptakan kondisi yang kondusif, aktif, inovatif, kreatif, dan menyenangkan.",
        ])
        sejarah = "\n".join([
            "SMP Muhammadiyah 2 Masaran berdiri secara resmi pada tanggal 5 Mei 1972 berdasarkan SK Pendirian Nomor: 110/C.2/KPTS/72.",
            "Riwayat kepemimpinan kepala sekolah: Drs. Mulyadi (1968–1970), CH. Widiarto (1971–1973), Ahmad Sukiban, BA. (1974–1976), Giman N.W. (1977–1979), Drs. Moh. Paidi (1980–1997), H. Giman, S.Pd. (1998–2009), Widodo, S.Ag. (2009–2018), Mulyadi, S.Pd.I., M.M. (2018–2024), dan Sukarno, S.Ag. (2024–sekarang).",
        ])
        tentang = (
            "SMP Muhammadiyah 2 Masaran (NPSN: 20312887) adalah sekolah swasta "
            "di bawah naungan Majelis Dikdasmen PDM Kabupaten Sragen yang terakreditasi Unggul / A."
        )
        profil, created = Profil.objects.update_or_create(pk=1, defaults={
            "nama": "SMP Muhammadiyah 2 Masaran",
            "nama_singkat": "SMP Muh 2 Masaran",
            "jenis": "AUM pendidikan",
            "organisasi_induk": "Majelis Dikdasmen PDM Kabupaten Sragen",
            "tagline": "Islami, Unggul, Berbudaya dan Berkemajuan",
            "tentang": tentang,
            "sejarah": sejarah,
            "visi": visi,
            "misi": misi,
            "alamat": "Jl. Raya Sragen – Solo Km. 10, Masaran, Kabupaten Sragen, Jawa Tengah 57282",
            "telepon": "0271-8200212",
            "email": "mail@smpmuh2masaran.sch.id",
            "angka1_label": "Siswa aktif",
            "angka1_nilai": "355",
            "angka2_label": "Guru",
            "angka2_nilai": "24",
            "angka3_label": "Rombel / Akreditasi",
            "angka3_nilai": "13 / A",
        })

        Pengurus.objects.update_or_create(
            nama="Sukarno, S.Ag.",
            defaults={"jabatan": "Kepala Sekolah", "periode": "2024–sekarang", "urutan": 1},
        )

        program_list = [
            (
                "Pembinaan Keagamaan & Tahfidzul Qur'an",
                "Pembiasaan membaca Al-Qur'an, Tahfidzul Qur'an, Sholat Dhuha, dan Sholat Dzuhur berjamaah.",
                "Program pembinaan keagamaan yang dilaksanakan sebelum dan sesudah KBM meliputi tadarus Al-Qur'an, Tahfidzul Qur'an, Sholat Dhuha, serta Sholat Dzuhur berjamaah di sekolah.",
                1,
            ),
            (
                "Program Sekolah INSAN (Internet Aman dan Sehat)",
                "Ekosistem digital yang sehat dan aman bagi pelajar.",
                "Keikutsertaan sekolah dalam program kemitraan bersama UNICEF dan Yayasan Setara untuk menciptakan ekosistem digital yang aman dan sehat bagi pelajar.",
                2,
            ),
            (
                "Latihan Manasik Haji",
                "Pengenalan rukun dan syarat haji sejak dini bagi siswa kelas IX.",
                "Kegiatan rutin pembinaan praktik ibadah bagi siswa kelas IX untuk mengenalkan rukun dan syarat pelaksanaan ibadah haji sejak dini.",
                3,
            ),
        ]
        for nama, ringkasan, deskripsi, urutan in program_list:
            Layanan.objects.update_or_create(
                nama=nama,
                defaults={"ringkasan": ringkasan, "deskripsi": deskripsi, "urutan": urutan},
            )

        berita_list = [
            (
                "Penilaian Kinerja Kepala Sekolah (PKKS) SMP Muhammadiyah 2 Masaran",
                "Evaluasi berkala untuk mengukur dan meningkatkan mutu manajerial kepemimpinan sekolah.",
                "SMP Muhammadiyah 2 Masaran secara berkala melaksanakan agenda evaluasi dan Penilaian Kinerja Kepala Sekolah (PKKS) guna mengukur serta meningkatkan mutu manajerial kepemimpinan di lingkungan sekolah.",
                timezone.make_aware(datetime(2026, 11, 12, 13, 34)),
            ),
            (
                "Pertemuan Forum Komunikasi dan Koordinasi Sekolah (FKKS) SMP Muhammadiyah Sragen",
                "Memperkuat sinergi antar-lembaga pendidikan Muhammadiyah di Kabupaten Sragen.",
                "SMP Muhammadiyah 2 Masaran berpartisipasi aktif dalam pertemuan Forum Komunikasi dan Koordinasi Sekolah (FKKS) SMP Muhammadiyah Kabupaten Sragen untuk memperkuat sinergi antar-lembaga pendidikan Muhammadiyah.",
                timezone.make_aware(datetime(2024, 10, 30, 11, 31)),
            ),
            (
                "Pesantren Kilat dan Berbagi Takjil On The Road",
                "Kegiatan keagamaan dan sosial siswa kelas 7, 8, dan 9 menyemarakkan Ramadhan.",
                "Kegiatan maraton keagamaan dan sosial berupa Pesantren Kilat serta Berbagi Takjil On The Road yang melibatkan siswa-siswi kelas 7, 8, dan 9 dalam rangka menyemarakkan bulan suci Ramadhan.",
                timezone.make_aware(datetime(2024, 4, 2, 7, 0)),
            ),
        ]
        for judul, ringkasan, isi, tgl in berita_list:
            Berita.objects.update_or_create(
                judul=judul,
                defaults={
                    "ringkasan": ringkasan,
                    "isi": isi,
                    "tanggal_terbit": tgl,
                    "status": "terbit",
                },
            )

        # Tanggal dari https://smpmuh2masaran.sch.id (diambil 28 Desember 2026).
        # Sumber tidak mencantumkan jam, jadi diisi 00.00.
        sekolah = "SMP Muhammadiyah 2 Masaran"
        agenda_list = [
            ("Penilaian Kinerja Kepala Sekolah Tahun 2026", datetime(2026, 11, 12), sekolah),
            ("Evaluasi Kinerja Kepala Sekolah Tahun 2024", datetime(2024, 11, 16), sekolah),
            ("Pertemuan FKKS SMP Muhammadiyah Kabupaten Sragen", datetime(2024, 10, 30), sekolah),
            ("Berbagi Takjil On The Road", datetime(2024, 4, 1), ""),
        ]
        for nama, tgl, tempat in agenda_list:
            Agenda.objects.update_or_create(
                nama=nama,
                defaults={"waktu_mulai": timezone.make_aware(tgl), "tempat": tempat},
            )

        Tautan.objects.get_or_create(url="https://muhammadiyah.or.id",
                                     defaults={"nama": "PP Muhammadiyah", "urutan": 1})
        Tautan.objects.get_or_create(url="https://smpmuh2masaran.sch.id",
                                     defaults={"nama": "Website Resmi SMP Muhammadiyah 2 Masaran", "urutan": 2})

        status = "dibuat" if created else "diperbarui"
        self.stdout.write(f"Data awal {status}.")
