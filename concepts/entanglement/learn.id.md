# Keterbelitan Kuantum (Entanglement)

- **ID Konsep Kanonis:** `quantum.fundamentals.entanglement`
- **Versi:** `0.1.0` | **Tingkat:** Menengah (`intermediate`) | **Validasi:** `L0`
- **Prasyarat:** `quantum.fundamentals.qubits`, `quantum.fundamentals.measurement`

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:
1. Membedakan keadaan produk terpisahkan (*separable*) dengan keadaan murni terbelit (*entangled*) pada ruang dua-kubit $\mathbb{C}^2 \otimes \mathbb{C}^2$ menggunakan uji determinan.
2. Menghitung probabilitas gabungan (*joint*), probabilitas marginal, serta matriks kerapatan tereduksi (*reduced density matrix*) melalui jejak parsial (*partial trace*) bagi keadaan produk dan keempat keadaan Bell.
3. Membuktikan mengapa keterbelitan kuantum mematuhi prinsip tanpa pensinyalan (*no-signalling*) dan tidak memungkinkan komunikasi lebih cepat daripada cahaya.
4. Menjelaskan secara konseptual arti ketaksetaraan Bell (CHSH) dan signifikansi eksperimen Bell bebas celah (*loophole-free*).

## Penjelasan Intuitif

Pada sistem dua kubit, kadang setiap kubit punya keadaan masing-masing yang independen, misalnya kubit $A$ pada $|0\rangle$ dan kubit $B$ pada $|+\rangle$. Namun, ada keadaan gabungan seperti $|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$ yang **tidak dapat dipecah** menjadi keadaan terpisah bagi $A$ saja dan $B$ saja. Inilah **keterbelitan kuantum** (*quantum entanglement*). Secara keseluruhan sistem dua kubit ini berada dalam keadaan murni yang pasti, tetapi jika Anda hanya mengamati kubit $A$ sendirian (atau $B$ sendirian), hasilnya tampak acak sempurna 50/50—seluruh informasi tersimpan pada **korelasi antar-keduanya**.

## Definisi Istilah Penting

- **Keadaan Terpisahkan (*Separable Pure State*):** Keadaan dua kubit yang dapat ditulis sebagai produk tensor $|\psi_A\rangle \otimes |\psi_B\rangle$.
- **Keadaan Terbelit (*Entangled Pure State*):** Keadaan dua kubit yang mustahil difaktorkan menjadi $|\psi_A\rangle \otimes |\psi_B\rangle$.
- **Keadaan Bell:** Empat keadaan terbelit maksimal ortonormal: $|\Phi^\pm\rangle = \frac{1}{\sqrt{2}}(|00\rangle \pm |11\rangle)$ dan $|\Psi^\pm\rangle = \frac{1}{\sqrt{2}}(|01\rangle \pm |10\rangle)$.
- **Probabilitas Gabungan & Marginal:** Probabilitas pasangan hasil $P(a,b) = |c_{ab}|^2$, serta probabilitas satu kubit saja dengan menjumlahkan indeks kubit lain: $P_A(a) = P(a,0)+P(a,1)$.
- **Matriks Kerapatan Tereduksi & Jejak Parsial:** Deskripsi lokal kubit $A$ saja melalui $\rho_A = \mathrm{Tr}_B(|\Psi\rangle\langle\Psi|)$.
- **Prinsip Tanpa Pensinyalan (*No-Signalling*):** Operasi lokal atau pilihan pengukuran Alice pada kubit $A$ tidak pernah mengubah distribusi marginal $\rho_B$ yang dapat diamati Bob di lokasi jauh.
- **Ketaksetaraan Bell–CHSH:** Batas matematis $|S| \le 2$ bagi semua model variabel tersembunyi lokal klasik, yang dilampaui mekanika kuantum hingga batas Tsirelson $2\sqrt{2} \approx 2{,}828$.

## Penjelasan Bilangan Kompleks

Untuk $|\Psi\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle$, uji keterbelitan murni memakai determinan kompleks $D = c_{00}c_{11} - c_{01}c_{10}$. Meskipun amplitudo bersifat kompleks, **konkuransi** $C = 2|D| \in [0, 1]$ selalu riil: $C = 0$ berarti terpisahkan dan $C = 1$ berarti terbelit maksimal. Pada matriks kerapatan tereduksi $\rho_A$, elemen luar diagonal melibatkan konjugasi kompleks ($c_{00}c_{10}^* + c_{01}c_{11}^*$) agar $\rho_A$ bersifat Hermitian.

## Penjelasan Notasi Kuantum

Urutan basis dua kubit tetap konsisten *big-endian*: $|00\rangle, |01\rangle, |10\rangle, |11\rangle$. Jika amplitudo disusun dalam matriks 2×2 $M = \begin{pmatrix}c_{00} & c_{01}\\ c_{10} & c_{11}\end{pmatrix}$, maka matriks kerapatan tereduksi dapat dihitung cepat lewat $\rho_A = M M^\dagger$ dan $\rho_B = M^T M^*$.

## Analogi dengan Batasan yang Jelas

Sering dipakai analogi sepasang kaus kaki kiri dan kanan (atau kartu merah dan biru) yang dimasukkan acak ke dua amplop tertutup: membuka amplop Alice seketika memberi tahu isi amplop Bob. **Peringatan batas analogi (sangat penting):** analogi amplop ini hanyalah **korelasi klasik**, bukan keterbelitan kuantum! Pada amplop klasik, warna kartu sudah pasti sejak awal sehingga mustahil melanggar ketaksetaraan Bell–CHSH ($|S| \le 2$). Keterbelitan kuantum berbeda secara mendasar karena korelasinya bertahan lintas **basis pengukuran yang tidak saling kompatibel** (seperti basis-$Z$ dan basis-$X$ sekaligus) hingga mencapai $|S| = 2\sqrt{2}$.

## Penjelasan Persamaan Matematis

1. **Uji Terpisahkan Murni:** $D = c_{00}c_{11} - c_{01}c_{10} = 0 \iff$ keadaan produk.
2. **Hubungan Kemurnian Tereduksi dan Konkuransi:** $\mathrm{Tr}(\rho_A^2) = 1 - \frac{1}{2}C^2$. Untuk keadaan produk ($C = 0$), kemurniannya 1 (lokal murni); untuk keadaan Bell ($C = 1$), kemurniannya 0,5 (lokal campuran maksimal $\frac{1}{2}I$).
3. **Invariansi *No-Signalling*:** $\mathrm{Tr}_A\big((U_A \otimes I)\rho_{AB}(U_A^\dagger \otimes I)\big) = \mathrm{Tr}_A(\rho_{AB}) = \rho_B$.

## Contoh Perhitungan Langkah demi Langkah

**Contoh 1 (Uji Determinan dan Jejak Parsial pada $|\Phi^+\rangle$):**
- **Langkah 1 (Amplitudo):** $c_{00} = 1/\sqrt{2}, c_{01} = 0, c_{10} = 0, c_{11} = 1/\sqrt{2}$.
- **Langkah 2 (Uji Terpisahkan):** $D = (1/\sqrt{2})(1/\sqrt{2}) - 0 = 0{,}5 \neq 0$, sehingga $C = 2|0{,}5| = 1$ (terbelit maksimal).
- **Langkah 3 (Probabilitas Gabungan & Marginal):** $P(00) = 0{,}5$, $P(01) = 0$, $P(10) = 0$, $P(11) = 0{,}5$. Marginal kubit $A$: $P_A(0) = 0{,}5 + 0 = 0{,}5$, $P_A(1) = 0 + 0{,}5 = 0{,}5$ (sama untuk $B$).
- **Langkah 4 (Matriks Kerapatan Tereduksi):** $M = \frac{1}{\sqrt{2}}I \implies \rho_A = M M^\dagger = \begin{pmatrix}0{,}5 & 0\\ 0 & 0{,}5\end{pmatrix}$, dengan jejak $\mathrm{Tr}(\rho_A) = 1$ dan kemurnian $\mathrm{Tr}(\rho_A^2) = 0{,}25 + 0{,}25 = 0{,}5$.

**Contoh 2 (Verifikasi *No-Signalling*):** Jika Alice menerapkan gerbang Hadamard $H \otimes I$ pada $|\Phi^+\rangle$, keadaan global berubah menjadi $\frac{1}{2}(|00\rangle + |01\rangle + |10\rangle - |11\rangle)$, tetapi menghitung $\rho_B = \mathrm{Tr}_A(|\Psi'\rangle\langle\Psi'|)$ tetap menghasilkan $\begin{pmatrix}0{,}5 & 0\\ 0 & 0{,}5\end{pmatrix}$ dan marginal Bob tetap (0,5; 0,5). Bob sama sekali tidak dapat mendeteksi apakah Alice menerapkan $H$ atau tidak.

## Hubungan dengan Matematika, Fisika, dan Kimia

- **Matematika:** Produk tensor, determinan matriks 2×2, operasi jejak parsial, dan ketaksetaraan korelasi probabilitas.
- **Fisika:** Pengujian eksperimental ketaksetaraan Bell (Freedman–Clauser 1972, Aspect dkk. 1982, uji bebas celah Hensen dkk. & Giustina dkk. 2015) berkaitan langsung dengan Hadiah Nobel Fisika 2022.
- **Kimia:** Dua elektron berpasangan pada ikatan kovalen molekul hidrogen (H₂) membentuk keadaan singlet spin $|\Psi^-\rangle = \frac{1}{\sqrt{2}}(|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)$, sebuah keadaan terbelit alami.

## Kesalahan Pemahaman Umum

1. **Mitos "keterbelitan memungkinkan pengiriman pesan instan lebih cepat dari cahaya":** Salah; prinsip *no-signalling* membuktikan secara matematis bahwa distribusi lokal Bob tidak berubah oleh tindakan lokal Alice.
2. **Mitos "korelasi sempurna di satu basis membuktikan keterbelitan":** Salah; korelasi klasik amplop tertutup juga memberi korelasi 100% di satu basis.
3. **Mitos "simulasi komputer nilai $S = 2\sqrt{2}$ adalah bukti eksperimen baru":** Salah; simulasi hanya menghitung prediksi matematis ideal mekanika kuantum, bukan data laboratorium.
4. **Mitos mistis/telepati kuantum:** Tidak ada dasar ilmiah yang menghubungkan keterbelitan kuantum dengan telepati atau kesadaran manusia.

## Latihan Konseptual

1. Mengapa mengamati hanya kubit Bob dari pasangan $|\Psi^-\rangle$ selalu menghasilkan distribusi acak 50/50, tidak peduli apakah Alice sudah mengukur kubitnya atau belum?
2. Mengapa uji ketaksetaraan CHSH membutuhkan **dua pilihan sudut pengukuran berbeda** di masing-masing pihak (Alice dan Bob), bukan hanya satu basis?

## Latihan Numerik

1. Periksa apakah $|\chi\rangle = \frac{1}{2}(|00\rangle + |01\rangle + |10\rangle - |11\rangle)$ merupakan keadaan terpisahkan atau terbelit, lalu hitung konkuransinya.
2. Untuk keadaan terbelit parsial $|\eta\rangle = \frac{3}{5}|00\rangle + \frac{4}{5}|11\rangle$, hitung determinan $D$, konkuransi $C$, dan kemurnian $\mathrm{Tr}(\rho_A^2)$.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena matriks kerapatan tereduksi Bob $\rho_B = \frac{1}{2}I$ tidak berubah oleh operasi lokal maupun pengukuran tak-selektif Alice (*no-signalling*). Korelasi hanya tampak setelah catatan hasil Alice dan Bob dibandingkan lewat komunikasi klasik.
- **Konseptual 2:** Pada satu basis saja, korelasi klasik dapat meniru seluruh statistik kuantum. Memvariasikan sudut pengukuran ke basis tak-kompatibel menguji apakah korelasi dapat dijelaskan oleh distribusi probabilitas bersama variabel tersembunyi lokal.
- **Numerik 1:** $c_{00} = c_{01} = c_{10} = 0{,}5$, $c_{11} = -0{,}5$. Determinan $D = (0{,}5)(-0{,}5) - (0{,}5)(0{,}5) = -0{,}25 - 0{,}25 = -0{,}5 \neq 0$. Konkuransi $C = 2|-0{,}5| = 1$, jadi $|\chi\rangle$ **terbelit maksimal**.
- **Numerik 2:** $D = (0{,}6)(0{,}8) - 0 = 0{,}48$, $C = 2(0{,}48) = 0{,}96$. Matriks $\rho_A = \mathrm{diag}(0{,}36; 0{,}64)$, sehingga kemurniannya $\mathrm{Tr}(\rho_A^2) = 0{,}36^2 + 0{,}64^2 = 0{,}1296 + 0{,}4096 = 0{,}5392$ (cocok dengan $1 - 0{,}5(0{,}96)^2 = 0{,}5392$).

## Kesimpulan

Keterbelitan kuantum muncul dari sifat tak-terfaktorkan vektor keadaan gabungan di ruang produk tensor. Meskipun korelasinya melampaui batas lokal-realis klasik pada uji Bell–CHSH (dan terkonfirmasi eksperimen bebas celah), mekanika kuantum secara ketat menjaga prinsip *no-signalling* sehingga selaras dengan relativitas khusus.
