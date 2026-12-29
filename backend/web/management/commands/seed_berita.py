from datetime import datetime

from django.core.management.base import BaseCommand

from web.models import Berita

SUMBER = "https://smpmuh2masaran.sch.id/read"

# (id_sumber, slug, tanggal terbit, judul, ringkasan)
DATA = [
    (74, "penilaian-kinerja-kepala-sekolah-pkks-smp-muhammadiyah-2-masaran", "2026-11-12 13:34",
     "Penilaian Kinerja Kepala Sekolah Tahun 2026",
     "Penilaian Kinerja Kepala Sekolah dilaksanakan di SMP Muh 2 Masaran pada Kamis, 12 November 2026."),
    (72, "evaluasi-kinerja-kepala-sekolah-tahun-2024", "2024-11-18 09:36",
     "Evaluasi Kinerja Kepala Sekolah Tahun 2024",
     "Evaluasi kinerja kepala sekolah berlangsung pada Sabtu, 16 November 2024."),
    (69, "pertemuan-forum-komunikasi-dan-koordinasi-sekolah-fkks-smp-muhammadiyah-sragen", "2024-10-30 11:31",
     "Pertemuan FKKS SMP Muhammadiyah Kab. Sragen",
     "SMP Muhammadiyah 2 Masaran menjadi tempat pertemuan FKKS SMP Muhammadiyah se-Kabupaten Sragen."),
    (62, "berbagi-takjil-on-the-road", "2024-04-02 07:00",
     "Berkah Ramadhan: Berbagi Takjil On The Road",
     "Panitia Ramadhan membagikan takjil di jalan pada 1 April 2024 sebagai wujud kepedulian sosial."),
    (61, "pesantren-kilat-ramadhan-1445", "2024-03-31 07:00",
     "Pesantren Kilat Ramadhan 1445 H",
     "Pesantren Kilat diikuti siswa kelas 7, 8, dan 9 dalam rangkaian kegiatan Ramadhan."),
    (60, "latihan-manasik-haji", "2024-02-29 08:46",
     "Siswa Ikuti Latihan Manasik Haji",
     "Siswa kelas IX berlatih manasik haji untuk mengenal rukun dan syarat haji."),
    (58, "apel-milad-muhammadiyah-111", "2023-11-18 12:27",
     "Apel Milad Muhammadiyah ke-111",
     "Sekolah menggelar apel untuk memperingati Milad Muhammadiyah ke-111."),
    (59, "program-sekolah-insan", "2023-11-14 12:05",
     "Program Sekolah INSAN di SMP Muh 2 Masaran",
     "Program Sekolah Internet Aman dan Sehat (INSAN) dari UNICEF dan Setara."),
    (57, "pemilihan-ketua-ipm-2023", "2023-01-14 08:16",
     "Pemilihan Ketua IPM 2023",
     "Pemilihan ketua IPM untuk periode kepengurusan berikutnya."),
    (56, "kandidat-ketua-ipm", "2023-01-14 08:06",
     "Kandidat Calon Ketua IPM",
     "Pengumuman daftar kandidat calon ketua IPM SMP Muh 2 Masaran."),
    (52, "pkks-2021", "2021-10-15 10:52",
     "Kegiatan PKKS SMP Muhammadiyah 2 Masaran",
     "Penilaian Kinerja Kepala Sekolah tahun 2021 dilaksanakan pada Selasa, 12 Oktober 2021."),
    (53, "vaksinasi-covid-19-pertama", "2021-09-17 12:00",
     "Vaksinasi Covid-19 ke-1 Siswa",
     "Vaksinasi Covid-19 tahap pertama bagi siswa pada 17 September 2021."),
    (48, "ppdb-2021-2022", "2021-02-08 10:40",
     "PPDB Tahun 2021/2022",
     "Penerimaan peserta didik baru tahun pelajaran 2021/2022 dibuka mulai 15 Februari 2021."),
    (47, "asesmen-nasional-vs-ujian-nasional", "2020-10-21 12:19",
     "Asesmen Nasional vs. Ujian Nasional",
     "Mengenal persamaan dan perbedaan Asesmen Nasional dengan Ujian Nasional."),
    (46, "pts-gasal-daring-2020", "2020-09-15 09:44",
     "PTS Gasal Daring Tahun Pelajaran 2020/2021",
     "Penilaian tengah semester gasal di masa pembelajaran daring akibat pandemi."),
    (45, "pembagian-kelas-2020", "2020-07-12 08:14",
     "Pembagian Kelas Peserta Didik Baru 2020/2021",
     "Informasi pembagian kelas bagi peserta didik baru tahun 2020/2021."),
    (44, "juknis-penulisan-ijazah-2020", "2020-04-23 20:10",
     "Juknis Penulisan Ijazah Tahun 2019/2020",
     "Petunjuk teknis penulisan ijazah jenjang SD, SMP, SMA, dan SMK."),
    (40, "pkks-2019", "2019-12-10 23:44",
     "PKKS 2019",
     "Agenda Penilaian Kinerja Kepala Sekolah oleh pengawas dari Dinas Pendidikan."),
    (26, "pretest-ppg-2019", "2019-09-28 09:06",
     "Pendaftaran Seleksi Akademik PPG (Pretest 2019)",
     "Informasi pendaftaran pretest PPG Dalam Jabatan tahun 2019."),
]


class Command(BaseCommand):
    help = "Menambahkan berita dari situs resmi sekolah (aman dijalankan berulang)."

    def handle(self, *args, **options):
        baru = 0
        for nomor, slug, waktu, judul, ringkasan in DATA:
            _, dibuat = Berita.objects.get_or_create(
                slug=slug,
                defaults={
                    "judul": judul,
                    "ringkasan": ringkasan,
                    "isi": f"{ringkasan}\n\nBaca selengkapnya: {SUMBER}/{nomor}/",
                    "tanggal_terbit": datetime.fromisoformat(f"{waktu}+07:00"),
                    "status": "terbit",
                },
            )
            baru += dibuat
        self.stdout.write(self.style.SUCCESS(f"{baru} berita baru ditambahkan."))
