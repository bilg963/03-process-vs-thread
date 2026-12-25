# Process vs Thread Demo Lab

Bu çalışma, işletim sistemindeki **process (süreç)** ve **thread (iş parçacığı)** kavramlarının farkını pratikte gözlemlemek için hazırlanmıştır. Aynı işlemci yoğunluklu (CPU-bound) görev üç farklı yöntemle çalıştırılır ve süreleri karşılaştırılır:

1. **Single Thread** (Tek iş parçacığı)
2. **Multi Thread** (Çoklu iş parçacığı)
3. **Multi Process** (Çoklu süreç)

---

## 1. Process ve Thread Farkı Nedir?

> **Temel Kural:** **Thread aynı process içinde çalışır, process ayrı bellek alanına sahiptir.**

* **Process (Süreç):** İşletim sisteminde çalışan bağımsız bir program örneğidir. Her process'in kendine ait **ayrı bellek alanı (RAM)**, kaynakları ve benzersiz bir kimliği (**PID**) vardır. Bir process çöktüğünde diğer process'ler bundan etkilenmez.
* **Thread (İş Parçacığı):** Bir process'in içinde çalışan daha küçük yürütme birimleridir. Aynı process içindeki tüm thread'ler **aynı bellek alanını (RAM) ve aynı PID'yi paylaşır**. Oluşturulmaları process'e göre daha hafiftir, ancak paylaşılan bellek nedeniyle eşzamanlı erişimde dikkat (senkronizasyon) gerekir.

| Özellik | Process (Süreç) | Thread (İş Parçacığı) |
| :--- | :--- | :--- |
| **Bellek Alanı** | Her process'in **ayrı bellek alanı** vardır | Aynı process içindeki thread'ler **aynı belleği paylaşır** |
| **İzolasyon** | Yüksek (biri çökerse diğerleri etkilenmez) | Düşük (biri çökerse tüm process etkilenebilir) |
| **Oluşturma Maliyeti** | Daha yüksek (yeni bellek alanı ayrılır) | Daha düşük (mevcut process içinde açılır) |
| **CPU Kullanımı (Python)** | Birden fazla CPU çekirdeğinde **gerçek paralel** çalışır | Python **GIL** nedeniyle CPU-bound işlerde tek çekirdekle sınırlı kalır |

---

## 2. CPU Kullanımı ve OS Scheduling (İşletim Sistemi Zamanlaması)

* **OS Scheduling:** İşletim sistemi çekirdeğindeki zamanlayıcı (scheduler), çalışan process ve thread'lerin hangi CPU çekirdeğinde, ne kadar süre çalışacağına karar verir.
* **Single Thread:** Tüm görevler tek bir thread üzerinde sırayla çalışır; yalnızca tek bir CPU çekirdeği kullanılır.
* **Multi Thread (Python & GIL Etkisi):** Görevler aynı process içinde birden fazla thread'e bölünür. Ancak standart Python'da (CPython) bulunan **GIL (Global Interpreter Lock)** mekanizması, aynı anda yalnızca tek bir thread'in Python bytecode'u çalıştırmasına izin verir. Bu nedenle işlemci ağırlıklı (CPU-bound) işlerde thread'ler gerçek paralellik sağlayamaz; üstelik işletim sisteminin thread'ler arasında geçiş yapması (**context switching**) ekstra maliyet oluşturabilir. *(Not: Ağ isteği veya dosya okuma gibi I/O-bound işlerde multi-threading ciddi hız kazancı sağlar.)*
* **Multi Process:** Her görev ayrı bir process (ve dolayısıyla ayrı bir Python yorumlayıcısı ve ayrı bellek alanı) olarak başlatılır. İşletim sistemi bu process'leri **farklı CPU çekirdeklerine** dağıtır ve görevler gerçekten aynı anda (paralel) çalışarak çok daha kısa sürede biter.

---

## 3. Dosya Yapısı

```text
03-process-vs-thread/
├── single_thread.py   # Aynı işi tek thread ile sırayla çalıştırır
├── multi_thread.py    # Aynı işi aynı process içinde 4 thread ile çalıştırır
├── multi_process.py   # Aynı işi 4 ayrı process ile paralel çalıştırır
└── README.md          # Kavram açıklamaları, çalıştırma rehberi ve sonuçlar
```

---

## 4. Nasıl Çalıştırılır?

```bash
cd 03-process-vs-thread
python3 single_thread.py
python3 multi_thread.py
python3 multi_process.py
```

---

## 5. Ölçülen Çıktı ve Karşılaştırma

Aynı iş (`4` görev × `25.000.000` kare toplama döngüsü) bu bilgisayarda çalıştırıldığında elde edilen gerçek sonuçlar:

```text
Single thread: 6.9s
Multi thread: 7.2s
Multi process: 2.0s
```

### Sonuçların Yorumu
* **Single thread (6.9s):** Tüm görevler tek bir process (`1 PID`) ve tek bir thread üzerinde sırayla tamamlandı.
* **Multi thread (7.2s):** 4 thread **aynı process (`1 PID`) içinde** çalıştı. Python'daki GIL nedeniyle aynı anda yalnızca tek thread hesaplama yapabildi; thread'ler arası geçiş (**OS scheduling / context switching**) maliyeti eklendiği için tek thread'den biraz daha uzun sürdü.
* **Multi process (2.0s):** 4 ayrı alt process (**4 farklı PID** ve **ayrı bellek alanları**) oluşturuldu. İşletim sistemi bunları farklı CPU çekirdeklerine dağıtarak paralel çalıştırdı ve süre yaklaşık **3.5 kat** kısaldı.
