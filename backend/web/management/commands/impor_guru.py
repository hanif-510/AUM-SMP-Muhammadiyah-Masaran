"""Impor guru & tendik dari direktori publik sekolah (diambil 28 Desember 2026).

Hanya nama, jenis tugas, dan foto. NIK dan data kelahiran sengaja tidak disimpan.
Jalankan: uv run python manage.py impor_guru
"""
from pathlib import Path
from urllib.request import Request, urlopen

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError

from web.models import Pengurus

FOTO = "https://smpmuh2masaran.sch.id/media_library/employees/"
LOKAL = Path(__file__).resolve().parents[2] / "foto_guru"
MAPEL, BK, TU = "Guru Mata Pelajaran", "Guru BK", "Tenaga Administrasi Sekolah"

# (nama, jabatan, berkas foto atau "" jika sekolah belum memasang foto)
DATA = [
    ("Sukarno, S.Ag.", "Kepala Sekolah", "8ed463e44dfd0b5989776c2aa7fad859.jpg"),
    ("Adnan Kusuma", MAPEL, "3d280fc27f979f581450b151b5b01216.jpg"),
    ("Ardyanti Nadya Azhari", BK, ""),
    ("Bambang Sudarsono", MAPEL, "579b5ae1a387df7143ec69df8dc464d0.jpg"),
    ("Dewi Handayani", TU, ""),
    ("Donny Suryo Putro", MAPEL, ""),
    ("Dwi Daryanto", MAPEL, ""),
    ("Eka Widiastono", MAPEL, ""),
    ("Endang Ismei", TU, ""),
    ("Eni Tria Yulianti", MAPEL, "c07fecd7863f6dc0d0c71e829f01dfbf.jpg"),
    ("Hanifah Kusumaningrum", MAPEL, "437909275d90ece4bcab392a4014a3a8.png"),
    ("Hasan Munafri", TU, ""),
    ("Khoirunnisa' Rahmawati", MAPEL, "5dbf40dd6506750adb8abf1345b7b151.png"),
    ("Linda Susilowati", MAPEL, "08c866c06fd224f17c36fdff4761a8f2.jpg"),
    ("Muhammad Amin Ro'is", MAPEL, ""),
    ("Ngadino", MAPEL, ""),
    ("Novita Dwi Aryani", MAPEL, "9233273c9a0099740575da7e715260b5.png"),
    ("Puji Astuti", MAPEL, "00295013b5a4b4c7fd6027a52f445197.jpg"),
    ("Purwaningsih", MAPEL, "4b6512d207df19764f01e367467def95.jpg"),
    ("Siti Komariah", "", "a2a37bbc8ae756ab66af8fc318178519.jpg"),
    ("Sri Kamtini", "", "33602d57c04a26eebc521be8fcb8def9.jpg"),
    ("Sri Wibawaningsih", MAPEL, "a5475ee7b9f01654e433409a6b9a0d0b.jpg"),
    ("Sriyadi", TU, "9c34cfd081df5301982cf40bf8d6ebd9.jpg"),
    ("Sudarsi", BK, "55355b4dd7d233b92ecfc8438a2bde08.jpg"),
    ("Suparmi", "Pustakawan", "e5a568a6f7055a5ece122bef1f3cb717.jpg"),
    ("Tri Diyah Ayu Fitasari", MAPEL, "a372a3a9e688eb49c1759e2afc87a8ea.png"),
    ("Widodo", MAPEL, "65a0f1c8a4a2ba6f34fa160217aaed32.jpg"),
    ("Wiranto", BK, "bb25dacf843f67184d3b8c926d0adfdc.jpg"),
    ("Yasinta Arizona Noorwandani", MAPEL, "2f59671b717593a544567263f166aaaa.png"),
    ("Yassar Rahma Istikomah", MAPEL, "3e8841d033ac9fb5e2e59e79abaf057e.png"),
]


class Command(BaseCommand):
    help = "Impor guru dan tenaga kependidikan beserta foto."

    def handle(self, *args, **kwargs):
        lokal = settings.DATABASES["default"].get("HOST") in (None, "", "localhost", "127.0.0.1", "db")
        s3 = "s3" in settings.STORAGES["default"]["BACKEND"].lower()
        if not lokal and not s3:
            raise CommandError(
                "Database online tetapi S3_BUCKET kosong: foto hanya akan tersimpan di laptop "
                "dan rusak di website. Isi variabel S3_* di backend/.env dulu."
            )

        for urutan, (nama, jabatan, berkas) in enumerate(DATA, start=1):
            orang, _ = Pengurus.objects.update_or_create(
                nama=nama, defaults={"jabatan": jabatan, "urutan": urutan}
            )
            if berkas and not orang.foto:
                # Pakai foto di web/foto_guru jika ada; jika tidak, unduh dari situs sekolah
                lokal_foto = LOKAL / f"{nama.split(',')[0].lower()}.jpg"
                try:
                    if lokal_foto.exists():
                        isi, simpan = lokal_foto.read_bytes(), lokal_foto.name.replace(" ", "-")
                    else:
                        req = Request(FOTO + berkas, headers={"User-Agent": "Mozilla/5.0"})
                        with urlopen(req, timeout=30) as res:
                            isi, simpan = res.read(), berkas
                    orang.foto.save(simpan, ContentFile(isi), save=True)
                except Exception as e:
                    self.stderr.write(f"Foto {nama} gagal: {e}")
            self.stdout.write(f"{urutan}. {nama}")

        self.stdout.write(self.style.SUCCESS("Selesai."))
