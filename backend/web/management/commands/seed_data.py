from django.core.management.base import BaseCommand
from web.models import Profil, Tautan

class Command(BaseCommand):
    help = "Isi data awal. Lengkapi hanya dengan data riil yang bersumber."
    def handle(self, *args, **kwargs):
        kosong = "belum tersedia"
        visi = "Islami, Unggul, Berbudaya dan Berkemajuan"
        misi = "\n".join([
            "Melaksanakan pembinaan dan peningkatan kegiatan keagamaan terutama membaca Al-Qur'an sebelum dan sesudah KBM, Tahfidzul Qur'an, Sholat Dhuha serta Sholat Dzuhur berjamaah di sekolah.",
            "Melaksanakan pembinaan dan melatih siswa berkarakter, berbudi pekerti luhur serta berakhlak mulia dengan berlandaskan keimanan kepada Allah SWT.",
            "Melaksanakan kegiatan pembelajaran dan bimbingan secara kontinyu, efektif dan efisien.",
            "Menciptakan kondisi yang kondusif, aktif, inovatif, kreatif, dan menyenangkan.",
        ])
        profil, created = Profil.objects.update_or_create(pk=1, defaults={
            "nama": "SMP Muhammadiyah 2 Masaran",
            "nama_singkat": "SMP Muh 2 Masaran",
            "tentang": kosong,
            "sejarah": kosong,
            "visi": visi,
            "misi": misi,
            "alamat": kosong,
        })
        Tautan.objects.get_or_create(url="https://muhammadiyah.or.id",
                                     defaults={"nama": "PP Muhammadiyah"})
        Tautan.objects.get_or_create(url="https://smpmuh2masaran.sch.id",
                                     defaults={"nama": "Website Resmi SMP Muhammadiyah 2 Masaran"})
        status = "dibuat" if created else "diperbarui"
        self.stdout.write(f"Data awal {status}.")
