# LEducation - Tədris Platforması

LEducation, tələbələr üçün interaktiv öyrənmə təcrübəsi təqdim edən bir veb platformadır. Bu platforma vasitəsilə tələbələr müxtəlif fənlər üzrə testlər həll edə, nəticələrini görə bilər və digər tələbələrlə rəqabət apara bilərlər.

## Xüsusiyyətlər

- **Müxtəlif Mövzular** - Müxtəlif fənlər üzrə geniş çeşidli testlər
- **İnterfeys** - İstifadəçi dostu və intuitiv interfeys
- **Dark/Light Mode** - İstifadəçi üstünlüyünə uyğun tema seçimi
- **Real vaxt nəticələr** - Testlərdən dərhal nəticə əldə etmək
- **İctimai reytinq** - Digər tələbələrlə nəticələri müqayisə etmək

## Quraşdırma

### Tələb olunan proqramlar

- Python 3.8+
- Node.js 14+ (Frontend üçün)
- PostgreSQL (Varsayılan olaraq SQLite istifadə olunur)

### Quraşdırma Addımları

1. **Zipdən çıxart**

2. **Virtual mühit yaradın və aktivləşdirin**
   ```bash
   python -m venv venv
   # Windows üçün:
   .\venv\Scripts\activate
   # Mac/Linux üçün:
   source venv/bin/activate
   ```

3. **Tələb olunan paketləri quraşdırın**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verilənlər bazasını hazırlayın**
   ```bash
   python manage.py migrate
   ```

5. **Super istifadəçi yaradın**
   ```bash
   python manage.py createsuperuser
   ```

6. **Frontend üçün paketləri quraşdırın**
   ```bash
   npm install
   ```

7. **Frontend assetlərini yığın**
   ```bash
   npm run build:prod
   ```

8. **Serveri başladın**
   ```bash
   python manage.py runserver
   ```

9. **Brauzerdə açın**
   ```
   http://127.0.0.1:8000/
   ```

## İstifadə

1. **Qeydiyyatdan keçin** - Yeni hesab yaradın
2. **Daxil olun** - Hesabınıza daxil olun
3. **Testlərə baxın** - Mövcud testləri görüntüləyin
4. **Testi başladın** - İstədiyiniz testi seçib başlada bilərsiniz
5. **Nəticələri yoxlayın** - Testdən sonra nəticələrinizi görə bilərsiniz

## İnkişaf üçün

### Frontend üçün development serveri başlatmaq

```bash
npm run dev
```

### Testləri işlətmək

```bash
python manage.py test
```

### Admin panelinə giriş

Admin panelinə giriş üçün:
```
http://127.0.0.1:8000/admin/
```
Daha əvvəl yaratdığınız super istifadəçi məlumatları ilə daxil ola bilərsiniz.

## Texnologiyalar

- **Backend**: Django
- **Frontend**: HTML, CSS (Tailwind CSS), JavaScript
- **Verilənlər bazası**: SQLite (İnkişaf üçün), PostgreSQL (İstehsal üçün tövsiyə olunur)
- **Digər**: Flowbite (UI komponentləri üçün)

## Lisenziya

Bu layihə MIT lisenziyası ilə lisenziyalaşdırılıb. Daha çox məlumat üçün `LICENSE` faylına baxın.

## Əlaqə

Layihə haqqında suallarınız üçün [elektron poçt ünvanı] ilə əlaqə saxlaya bilərsiniz.
