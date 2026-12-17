# Kubit (Qubits)

- **ID Konsep Kanonis:** `quantum.fundamentals.qubits`
- **Versi:** `0.1.0` | **Tingkat:** Menengah (`intermediate`) | **Validasi:** `L0`
- **Prasyarat:** `quantum.fundamentals.measurement`

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:
1. Membedakan bit klasik dengan kubit (*qubit*) dalam ruang Hilbert $\mathbb{C}^2$.
2. Menyatakan keadaan murni satu kubit dalam sudut bola Bloch $(\theta, \phi)$ serta menghitung koordinat vektor Bloch $(r_x, r_y, r_z) = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$.
3. Membangun keadaan dua kubit di $\mathbb{C}^4$ menggunakan produk tensor dengan konvensi urutan basis standar (*big-endian*) $|00\rangle, |01\rangle, |10\rangle, |11\rangle$.
4. Menjelaskan batasan informasi klasik yang dapat diakses (batas Holevo), larangan kloning kuantum, dan perbedaan kubit matematis ideal dengan kubit fisik berderau (*noisy*).

## Penjelasan Intuitif

Bit klasik ibarat sakelar lampu yang hanya memiliki dua posisi: mati (`0`) atau menyala (`1`). Sebaliknya, sebuah **kubit** (*quantum bit*) adalah sistem kuantum dua tingkat yang keadaannya dapat direpresentasikan oleh titik mana pun pada permukaan sebuah bola satuan abstrak bernama **Bola Bloch**: kutub utara adalah $|0\rangle$, kutub selatan adalah $|1\rangle$, dan seluruh permukaan di antara keduanya mewakili superposisi dengan berbagai bobot dan fase relatif. Namun ingat: saat kita mengukur kubit pada basis komputasi, hasilnya tetap hanya satu bit klasik (`0` atau `1`).

## Definisi Istilah Penting

- **Kubit (*Qubit*):** Unit dasar informasi kuantum berdimensi ruang Hilbert $\mathbb{C}^2$; istilah ini diperkenalkan oleh Benjamin Schumacher (1995).
- **Bola Bloch (*Bloch Sphere*):** Representasi geometris permukaan bola berjari-jari 1 untuk seluruh keadaan murni satu kubit (mengabaikan fase global).
- **Operator Pauli ($I, X, Y, Z$):** Empat matriks Hermitian 2×2 fundamental yang nilai ekspektasinya langsung memberi koordinat Bloch.
- **Produk Tensor ($\otimes$):** Operasi penggabungan ruang keadaan dua sistem, misalnya $\mathbb{C}^2 \otimes \mathbb{C}^2 = \mathbb{C}^4$ untuk dua kubit.
- **Konvensi Urutan Basis (*Big-Endian*):** Urutan standar komponen vektor dua kubit pada paket ini adalah $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ (digit kiri = kubit $A$, digit kanan = kubit $B$).

## Penjelasan Bilangan Kompleks

Secara umum, $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ memiliki 4 parameter riil (bagian riil dan imajiner dari $\alpha$ dan $\beta$). Syarat normalisasi $|\alpha|^2 + |\beta|^2 = 1$ mengurangi 1 parameter, dan invariansi fase global mengurangi 1 parameter lagi, sehingga tersisa tepat **2 sudut riil** ($\theta \in [0,\pi], \phi \in [0, 2\pi)$) yang memetakan kubit ke permukaan bola 3D.

## Penjelasan Notasi Kuantum

$$|\psi\rangle = \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle.$$
Enam titik utama pada Bola Bloch:
- Sumbu $z$: $|0\rangle = (0,0,+1)$ dan $|1\rangle = (0,0,-1)$.
- Sumbu $x$: $|+\rangle = (+1,0,0)$ dan $|-\rangle = (-1,0,0)$.
- Sumbu $y$: $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle+i|1\rangle) = (0,+1,0)$ dan $|-i\rangle = (0,-1,0)$.

Untuk dua kubit independen $|\psi_A\rangle = (a_0, a_1)^T$ dan $|\psi_B\rangle = (b_0, b_1)^T$, produk tensornya adalah:
$$|\psi_A\rangle \otimes |\psi_B\rangle = \begin{pmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{pmatrix}.$$

## Analogi dengan Batasan yang Jelas

Bola Bloch mirip dengan bola dunia (lintang $\theta$ dan bujur $\phi$). **Batasan kritis yang wajib dipahami:**
1. Bola Bloch **bukanlah** lintasan fisik partikel di ruang 3D nyata; ia adalah peta abstrak dari amplitudo probabilitas kompleks.
2. Keadaan ortogonal $|0\rangle$ dan $|1\rangle$ terpisah sudut 180° (kutub utara dan kutub selatan), bukan 90°, akibat faktor setengah sudut $\theta/2$.
3. Pada kutub utara dan selatan ($\theta = 0$ atau $\pi$), sudut bujur $\phi$ tidak bermakna (*degenerate*), sama seperti garis bujur di Kutub Utara Bumi.

## Penjelasan Persamaan Matematis

1. **Koordinat Vektor Bloch:** $r_x = 2\,\mathrm{Re}(\alpha^*\beta) = \langle X\rangle$, $r_y = 2\,\mathrm{Im}(\alpha^*\beta) = \langle Y\rangle$, $r_z = |\alpha|^2 - |\beta|^2 = \langle Z\rangle$, dengan $r_x^2 + r_y^2 + r_z^2 = 1$ untuk keadaan murni.
2. **Probabilitas Pengukuran dari Vektor Bloch:** $P(0) = \frac{1+r_z}{2}$, $P(+) = \frac{1+r_x}{2}$, dan $P(+i) = \frac{1+r_y}{2}$.

## Contoh Perhitungan Langkah demi Langkah

**Contoh 1 (Sudut Bloch ke Vektor Bloch & Probabilitas):** Diberikan $\theta = \pi/3$ dan $\phi = \pi/2$.
- **Langkah 1:** $\alpha = \cos(\pi/6) = \frac{\sqrt{3}}{2}$, $\beta = e^{i\pi/2}\sin(\pi/6) = \frac{i}{2}$.
- **Langkah 2:** $\alpha^*\beta = \frac{\sqrt{3}}{4}i$, sehingga $r_x = 0$, $r_y = \frac{\sqrt{3}}{2} \approx 0{,}866025$, $r_z = \frac{3}{4} - \frac{1}{4} = 0{,}5$.
- **Langkah 3:** Jari-jari $\|\vec{r}\| = \sqrt{0 + 0{,}75 + 0{,}25} = 1{,}0$.
- **Langkah 4:** Probabilitas basis-$Z$: $P(0) = 0{,}75$, $P(1) = 0{,}25$. Basis-$X$: $P(+) = P(-) = 0{,}50$. Basis-$Y$: $P(+i) = \frac{1 + \sqrt{3}/2}{2} \approx 0{,}933013$.

**Contoh 2 (Produk Tensor Dua Kubit):** Hitung $|0\rangle \otimes |-\rangle$.
- $|0\rangle = (1, 0)^T$ dan $|-\rangle = (1/\sqrt{2}, -1/\sqrt{2})^T$.
- Hasilnya $(1/\sqrt{2}, -1/\sqrt{2}, 0, 0)^T = \frac{1}{\sqrt{2}}|00\rangle - \frac{1}{\sqrt{2}}|01\rangle$.

## Hubungan dengan Matematika, Fisika, dan Kimia

- **Matematika:** Menghubungkan koordinat bola 3D, matriks Pauli, dan hasil kali Kronecker (*tensor product*).
- **Fisika:** Berakar langsung pada fisika spin-1/2 dan persamaan Bloch pada resonansi magnetik nuklir (NMR).
- **Kimia:** Spektroskopi NMR kimia organik menggunakan manipulasi keadaan spin inti atom yang dimodelkan langsung dengan vektor Bloch.

## Kesalahan Pemahaman Umum

1. **Mengira satu kubit dapat menyimpan informasi tak terbatas:** Salah; menurut **batas Holevo**, tanpa keterbelitan awal kita hanya bisa mengekstrak maksimal 1 bit informasi klasik per kubit.
2. **Mengira keadaan kubit sembarang dapat disalin seperti bit klasik (`COPY`):** Salah; **teorema larangan kloning** (*no-cloning theorem*, Wootters & Zurek 1982) membuktikan linearitas kuantum melarang penyalinan sempurna keadaan kuantum tak diketahui.
3. **Mengira kubit laboratorium selalu ideal di permukaan bola:** Kubit fisik nyata mengalami derau relaksasi ($T_1$) dan defasa ($T_2$) sehingga vektor Bloch menyusut ke bagian dalam bola ($\|\vec{r}\| < 1$).

## Latihan Konseptual

1. Mengapa mengalikan keadaan $|+i\rangle$ dengan fase global $i$ tidak memindahkan titiknya pada Bola Bloch?
2. Mengapa $|0\rangle \otimes |1\rangle$ berbeda dengan $|1\rangle \otimes |0\rangle$ dalam konvensi urutan basis *big-endian*?

## Latihan Numerik

1. Tentukan vektor Bloch $(r_x, r_y, r_z)$ dari keadaan $|-i\rangle = \frac{1}{\sqrt{2}}(|0\rangle - i|1\rangle)$ dan periksa apakah $\|\vec{r}\| = 1$.
2. Hitung vektor 4-komponen untuk $|+\rangle \otimes |+\rangle$ serta probabilitas keempat hasil basis komputasinya.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena $r_x = 2\,\mathrm{Re}(\alpha^*\beta)$, $r_y = 2\,\mathrm{Im}(\alpha^*\beta)$, dan $r_z = |\alpha|^2 - |\beta|^2$; perkalian global $e^{i\gamma}$ saling menghilangkan pada $\alpha^*\beta = (e^{-i\gamma}\alpha^*)(e^{i\gamma}\beta)$ dan modulus kuadratnya tetap.
- **Konseptual 2:** Pada urutan *big-endian*, $|0\rangle\otimes|1\rangle = |01\rangle = (0,1,0,0)^T$ berarti kubit $A$ bernilai 0 dan kubit $B$ bernilai 1, sedangkan $|1\rangle\otimes|0\rangle = |10\rangle = (0,0,1,0)^T$ berarti sebaliknya.
- **Numerik 1:** $\alpha = 1/\sqrt{2}, \beta = -i/\sqrt{2} \implies \alpha^*\beta = -i/2$. Maka $r_x = 0$, $r_y = -1$, $r_z = 0$, dan $\|\vec{r}\| = \sqrt{0 + (-1)^2 + 0} = 1$.
- **Numerik 2:** $|+\rangle\otimes|+\rangle = \frac{1}{2}(1, 1, 1, 1)^T = \frac{1}{2}(|00\rangle + |01\rangle + |10\rangle + |11\rangle)$, sehingga $P(00) = P(01) = P(10) = P(11) = 0{,}25$.

## Kesimpulan

Kubit memetakan keadaan murni dua-tingkat ke permukaan satuan Bola Bloch melalui nilai ekspektasi Pauli, sementara produk tensor membangun ruang berdimensi 4 bagi dua kubit. Meskipun berparameter kontinu, kapasitas pembacaan informasi kubit dibatasi secara fundamental oleh batas Holevo dan teorema larangan kloning.
