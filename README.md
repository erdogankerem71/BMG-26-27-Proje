# Mini CPU Akümülatör Simülatörü

**Ders:** BLM101 – Dönem Projesi (4. Proje)
**Konu:** Makine Döngüsü ve Akümülatör (Accumulator) Tabanlı CPU
**Kitap Referansı:** Chapter 2 (2.1 Computer Architecture, 2.3 Program Execution: Fetch, Decode, Execute)

## Projenin Amacı

Bu proje, basit bir akümülatör tabanlı işlemcinin hafızadaki komutları nasıl adım adım çalıştırdığını gösteren bir Python simülatörüdür. Program, her adımda **Program Sayacı (PC)** ve **Akümülatör (ACC)** değerini ekrana yazdırır.

## Kullanılan Kavramlar

| Yazmaç | Görevi |
|--------|--------|
| **PC** (Program Counter) | Çalıştırılacak sıradaki komutun hafıza adresini tutar. |
| **IR** (Instruction Register) | Hafızadan getirilen ve o an işlenen komutu tutar. |
| **ACC** (Accumulator) | Tüm aritmetik işlemlerin yapıldığı ve sonucun saklandığı tek veri yazmacıdır. |

## Desteklenen Komutlar

| Komut | Açıklama |
|-------|----------|
| `LOAD X` | Akümülatöre X sayısını yükler. |
| `ADD X` | Akümülatöre X sayısını ekler. |
| `SUB X` | Akümülatörden X sayısını çıkarır. |
| `MUL X` | Akümülatördeki sayıyı X ile çarpar. |
| `HALT` | Programı durdurur. |

## Nasıl Çalıştırılır?

```bash
git clone https://github.com/erdogankerem71/BMG-26-27-Proje
cd BMG-26-27-Proje
python BLM101_24360859088_KeremErdogan
```

Program sizden komutları tek tek girmenizi ister. En fazla 5 komut girilebilir; `HALT` yazdığınızda giriş biter ve simülasyon başlar.

### Örnek Çalıştırma

Girdi:

```
Adres 0: LOAD 10
Adres 1: ADD 5
Adres 2: SUB 3
Adres 3: HALT
```

Çıktı:

```
--- Simülasyon başlıyor ---
[LOAD 10] PC: 1 | Akümülatör: 10
[ADD 5] PC: 2 | Akümülatör: 15
[SUB 3] PC: 3 | Akümülatör: 12
[HALT] PC: 4 | Akümülatör: 12
--- Program durdu (HALT) ---
Son değer: 12
```

## Algoritmik Mantık

Kod iki fonksiyondan oluşur:

### 1. `read_program()` – Hafızayı doldurma

- Kullanıcıdan satır satır komut alınır ve büyük harfe çevrilir.
- Komut geçerliyse (`LOAD/ADD/SUB/MUL` + tamsayı ya da tek başına `HALT`) `(opcode, operand)` çifti olarak `memory` listesine eklenir. Liste, simüle edilen hafızadır; liste indeksi hafıza adresidir.
- Geçersiz giriş için hata mesajı verilir ve aynı adres tekrar sorulur.
- Program `HALT` ile bitmediyse sonuna otomatik `HALT` eklenir; böylece simülatör hafıza sınırının dışına çıkmaz.

### 2. `run(memory)` – Makine döngüsü

`PC = 0` ve `ACC = 0` ile başlanır. Bir `while` döngüsü, `HALT` komutu çalışana kadar her turda üç adımı uygular:

1. **Fetch (Getir):** `IR = memory[PC]` ile sıradaki komut hafızadan alınır, ardından `PC` bir artırılır.
2. **Decode (Çöz):** `IR` içindeki komut, işlem kodu (`opcode`) ve operanda ayrılır.
3. **Execute (Yürüt):** `opcode` değerine göre akümülatör güncellenir (`LOAD` → atama, `ADD` → toplama, `SUB` → çıkarma, `MUL` → çarpma, `HALT` → döngü sonlanır).

Her turun sonunda `PC: <değer> | Akümülatör: <değer>` biçiminde durum raporu yazdırılır.

### Akış Özeti

```
Başla → PC=0, ACC=0
   ↓
 ┌─► Fetch:   IR = memory[PC]; PC += 1
 │      ↓
 │   Decode:  opcode, operand = IR
 │      ↓
 │   Execute: ACC güncellenir
 │      ↓
 │   Durum raporu yazdır
 │      ↓
 └── HALT değilse devam    HALT ise → Bitir
```

## Dosyalar

- `cpu_simulator.py` – simülatör kodu
- `README.md` – bu doküman
- `sunum.pdf` – proje sunumu

