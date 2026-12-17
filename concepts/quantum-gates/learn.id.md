# Gerbang Kuantum (Quantum Gates)

- **ID Konsep Kanonis:** `quantum.fundamentals.quantum-gates`
- **Versi:** `0.1.0` | **Tingkat:** Menengah (`intermediate`) | **Validasi:** `L0`
- **Prasyarat:** `quantum.fundamentals.qubits`

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:
1. Mendefinisikan gerbang kuantum ideal sebagai operator linear uniter ($U^\dagger U = I$) yang bersifat reversibel dan melestarikan normalisasi keadaan.
2. Menerapkan matriks eksplisit gerbang Identitas, Pauli-$X, Y, Z$, Hadamard ($H$), gerbang fase ($S, T, P(\phi)$), serta gerbang dua-kubit `CNOT` pada vektor keadaan.
3. Menyusun komposisi gerbang dengan tepat antara urutan diagram sirkuit (kiri-ke-kanan) dan urutan perkalian matriks (kanan-ke-kiri).
4. Membedakan gerbang logika klasik dengan gerbang kuantum uniter, serta memahami bahwa matriks matematis bukanlah spesifikasi perangkat keras fisik.

## Penjelasan Intuitif

Jika kubit adalah "data" yang tersimpan sebagai vektor kompleks di ruang Hilbert, maka **gerbang kuantum** adalah "instruksi" yang memutar atau mentransformasikan vektor tersebut secara presisi tanpa mengubah panjangnya. Berbeda dari gerbang klasik `AND` yang menggabungkan dua input menjadi satu output sehingga informasi hilang, setiap gerbang kuantum ideal bersifat **dapat dibalik (*reversible*)** sepenuhnya: selalu ada operasi kebalikan $U^\dagger$ yang mengembalikan kubit ke keadaan awal.

## Definisi Istilah Penting

- **Konjugasi Hermitian ($U^\dagger$):** Matriks hasil transpos sekaligus konjugasi kompleks setiap elemen $U$.
- **Operator Uniter ($U$):** Matriks persegi kompleks yang memenuhi $U^\dagger U = U U^\dagger = I$, sehingga inversnya adalah $U^{-1} = U^\dagger$.
- **Gerbang Hadamard ($H$):** Gerbang satu-kubit yang mengubah $|0\rangle \mapsto |+\rangle$ dan $|1\rangle \mapsto |-\rangle$, serta memenuhi $H^2 = I$.
- **Gerbang Fase ($P(\phi)$):** Gerbang diagonal $\mathrm{diag}(1, e^{i\phi})$ yang menambah fase relatif $\phi$ pada komponen $|1\rangle$ ($S = P(\pi/2)$, $T = P(\pi/4)$).
- **Gerbang `CNOT` (*Controlled-NOT*):** Gerbang dua-kubit yang membalik kubit target $B$ jika dan hanya jika kubit kontrol $A$ berada pada keadaan $|1\rangle$.

## Penjelasan Bilangan Kompleks

Matriks gerbang kuantum menggunakan bilangan kompleks secara langsung: misalnya Pauli-$Y = \begin{pmatrix}0 & -i\\ i & 0\end{pmatrix}$ dan $S = \begin{pmatrix}1 & 0\\ 0 & i\end{pmatrix}$. Karena syarat uniter melibatkan konjugasi kompleks ($U^\dagger U = I$), invers dari $S$ adalah $S^\dagger = \begin{pmatrix}1 & 0\\ 0 & -i\end{pmatrix}$, sebab $i \cdot (-i) = 1$.

## Penjelasan Notasi Kuantum

Dalam diagram sirkuit kuantum, waktu berjalan dari **kiri ke kanan**: gerbang $U_1$ diterapkan terlebih dahulu, lalu $U_2$. Dalam aljabar matriks yang bekerja pada vektor kolom $|\psi\rangle$ dari sebelah kiri, urutannya dibalik menjadi **kanan ke kiri**:
$$|\psi_{\text{keluaran}}\rangle = U_2 (U_1 |\psi_{\text{masukan}}\rangle) = (U_2 U_1)|\psi_{\text{masukan}}\rangle.$$
Untuk dua kubit dalam urutan *big-endian* ($|00\rangle, |01\rangle, |10\rangle, |11\rangle$), gerbang paralel $H$ pada kubit $A$ dan $I$ pada kubit $B$ ditulis $H \otimes I$.

## Analogi dengan Batasan yang Jelas

Gerbang satu-kubit dapat dibayangkan sebagai rotasi kaku pada Bola Bloch (misalnya Pauli-$X$ memutar 180° mengelilingi sumbu-$x$, Hadamard memutar 180° mengelilingi sumbu diagonal antara $x$ dan $z$). **Batasannya:** (1) analogi rotasi 3D hanya berlaku untuk satu kubit tunggal, bukan gerbang pengait seperti `CNOT` pada dua kubit; (2) gerbang matematis ideal tidak menggambarkan pulsa fisik laser/gelombang mikro atau derau di perangkat keras nyata.

## Penjelasan Persamaan Matematis

1. **Syarat Uniter & Pelestarian Norma:** $\|U|\psi\rangle\|^2 = \langle\psi|U^\dagger U|\psi\rangle = \langle\psi|I|\psi\rangle = \langle\psi|\psi\rangle = 1$.
2. **Identitas Aljabar Penting:** $H^2 = I$, $HZH = X$, $S^2 = Z$, $XY = iZ$, dan $\mathrm{CNOT}^2 = I_4$.

## Contoh Perhitungan Langkah demi Langkah

**Contoh 1 (Urutan Perkalian Non-Komutatif $X$ lalu $Z$):** Terapkan $X$ lebih dulu lalu $Z$ pada $|\psi\rangle = |0\rangle$.
- **Cara Bertahap:** $X|0\rangle = |1\rangle$, kemudian $Z|1\rangle = -|1\rangle$.
- **Cara Komposisi Matriks:** Matriks efektif adalah $ZX$ (bukan $XZ$):
$$ZX = \begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix}\begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix} = \begin{pmatrix}0 & 1\\ -1 & 0\end{pmatrix}, \qquad (ZX)\begin{pmatrix}1\\ 0\end{pmatrix} = \begin{pmatrix}0\\ -1\end{pmatrix} = -|1\rangle.$$

**Contoh 2 (Sirkuit Pembentuk Keadaan Bell $|\Phi^+\rangle$):** Mulai dari $|00\rangle$:
- **Langkah 1:** Terapkan $H \otimes I$: $(H|0\rangle)\otimes(I|0\rangle) = |+\rangle\otimes|0\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |10\rangle)$.
- **Langkah 2:** Terapkan $\mathrm{CNOT}_{A\to B}$: $|00\rangle \mapsto |00\rangle$ (kontrol 0) dan $|10\rangle \mapsto |11\rangle$ (kontrol 1).
- **Hasil Akhir:** $\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle) = |\Phi^+\rangle$.

## Hubungan dengan Matematika, Fisika, dan Kimia

- **Matematika:** Mengaplikasikan perkalian matriks-vektor, grup uniter $U(2)$ dan $U(4)$, serta produk Kronecker.
- **Fisika:** Evolusi waktu sistem kuantum terisolasi oleh persamaan Schrödinger selalu menghasilkan operator uniter $U(t) = e^{-iHt/\hbar}$.
- **Kimia:** Rangkaian pulsa resonansi pada spektroskopi NMR memanipulasi spin inti molekul menggunakan transformasi uniter setara rotasi kubit.

## Kesalahan Pemahaman Umum

1. **Tertukar urutan perkalian matriks dengan urutan sirkuit:** Ingat, gerbang paling kiri di sirkuit adalah matriks paling kanan di sebelah $|\psi\rangle$.
2. **Mengira proyektor $|0\rangle\langle 0|$ adalah gerbang kuantum:** Salah; proyektor tidak uniter dan tidak dapat dibalik (determinannya 0), ia adalah operator pengukuran, bukan gerbang uniter.
3. **Mengira `CNOT` dapat mengkloning kubit sembarang:** Pada keadaan superposisi $|+\rangle|0\rangle$, `CNOT` menghasilkan keadaan terbelit $|\Phi^+\rangle$, bukan $|+\rangle|+\rangle$.

## Latihan Konseptual

1. Mengapa gerbang logika klasik `AND` tidak dapat langsung direpresentasikan oleh satu matriks uniter 2×2?
2. Jika suatu matriks $U$ memenuhi $U^\dagger U = I$, apakah panjang (norma) vektor keadaan mungkin berubah setelah melewati gerbang $U$? Jelaskan alasannya.

## Latihan Numerik

1. Verifikasi secara eksplisit bahwa $HZH = X$ dengan mengalikan ketiga matriks 2×2.
2. Hitung hasil penerapan gerbang $S = \begin{pmatrix}1 & 0\\ 0 & i\end{pmatrix}$ pada keadaan $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, lalu terapkan $S$ sekali lagi.

## Jawaban dan Pembahasan

- **Konseptual 1:** Gerbang `AND` memetakan 2 bit input menjadi 1 bit output (4 input ke 2 output), sehingga tidak bijektif/tidak reversibel; gerbang uniter wajib persegi dan memiliki invers unik.
- **Konseptual 2:** Tidak mungkin berubah. Norma kuadrat keluaran adalah $\langle\psi|U^\dagger U|\psi\rangle = \langle\psi|I|\psi\rangle = \|\psi\|^2$, sehingga normalisasi selalu lestari secara eksak.
- **Numerik 1:** $HZ = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & -1\\ 1 & 1\end{pmatrix}$. Lalu $(HZ)H = \frac{1}{2}\begin{pmatrix}1 & -1\\ 1 & 1\end{pmatrix}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix} = \frac{1}{2}\begin{pmatrix}0 & 2\\ 2 & 0\end{pmatrix} = \begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix} = X$.
- **Numerik 2:** $S|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle) = |+i\rangle$. Menerapkan $S$ kedua kalinya memberi $S|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i^2|1\rangle) = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle) = |-\rangle$, konsisten dengan $S^2 = Z$ dan $Z|+\rangle = |-\rangle$.

## Kesimpulan

Gerbang kuantum ideal adalah operator uniter yang reversibel dan melestarikan normalisasi vektor keadaan. Kombinasi gerbang satu-kubit (Pauli, Hadamard, fase) dan gerbang dua-kubit `CNOT` membentuk dasar matematis manipulasi sirkuit kuantum sebelum melangkah ke keterbelitan.
