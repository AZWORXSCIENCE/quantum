# Keadaan Kuantum (Quantum States)

- **ID Konsep Kanonis:** `quantum.fundamentals.quantum-states`
- **Versi:** `0.1.0` | **Tingkat:** Pemula (`beginner`) | **Validasi:** `L0`
- **Prasyarat:** `chemistry.fundamentals.atomic-structure`, `math.probability.discrete-intro`

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:
1. Membedakan deskripsi keadaan klasik dan keadaan kuantum berbasis vektor bilangan kompleks.
2. Menggunakan notasi bra-ket Dirac untuk menghitung konjugasi kompleks, hasil kali dalam (*inner product*), ortogonalitas, dan normalisasi vektor keadaan.
3. Membedakan fase global yang tidak teramati dengan fase relatif yang memengaruhi interferensi kuantum.
4. Menjelaskan perbedaan dasar antara keadaan murni (*pure state*) dan keadaan campuran (*mixed state*), serta hubungannya dengan tingkat energi atom.

## Penjelasan Intuitif

Dalam fisika klasik, keadaan suatu benda cukup dijelaskan dengan angka nyata: misalnya posisi sebuah bola dan kecepatannya. Jika kita tidak tahu pasti posisi koin di bawah gelas, kita menggunakan daftar probabilitas klasik, misalnya 50% gambar dan 50% angka. Namun, pada skala atom dan subatom, alam tidak mengikuti aturan penjumlahan probabilitas klasik semata.

Dalam mekanika kuantum, keadaan suatu sistem dijelaskan oleh **vektor keadaan** berisi **bilangan kompleks** yang disebut **amplitudo probabilitas**. Kita tidak menjumlahkan probabilitas secara langsung; sebaliknya, kita mengolah amplitudo kompleks terlebih dahulu, lalu mengambil kuadrat modulusnya ($|c_k|^2$) untuk memperoleh probabilitas hasil pengukuran. Karena amplitudo kompleks memiliki besaran sekaligus arah fase, dua jalur kuantum dapat saling menguatkan atau saling meniadakan—sesuatu yang mustahil terjadi pada probabilitas klasik yang selalu bernilai non-negatif.

## Definisi Istilah Penting

- **Ruang Hilbert ($\mathcal{H}$):** Ruang vektor bilangan kompleks yang dilengkapi operasi hasil kali dalam. Untuk sistem diskrit berdimensi hingga $d = 2$ atau $d = 4$, ruang ini adalah $\mathbb{C}^2$ atau $\mathbb{C}^4$.
- **Ket ($|\psi\rangle$):** Vektor kolom kompleks yang merepresentasikan keadaan kuantum murni.
- **Bra ($\langle\phi|$):** Vektor baris pasangan dari ket yang diperoleh dengan melakukan transpos dan konjugasi kompleks terhadap setiap elemen ket.
- **Amplitudo Probabilitas ($c_k$):** Bilangan kompleks tak berdimensi pada komponen vektor keadaan; nilai $|c_k|^2$ menyatakan probabilitas menemukan sistem pada keadaan basis $|k\rangle$.
- **Normalisasi:** Syarat bahwa jumlah seluruh kuadrat modulus amplitudo sama dengan satu ($\sum_k |c_k|^2 = 1$).
- **Ortogonalitas:** Kondisi ketika hasil kali dalam dua vektor keadaan tak-nol bernilai nol ($\langle\phi|\psi\rangle = 0$), yang berarti kedua keadaan dapat dibedakan secara sempurna oleh pengukuran yang sesuai.
- **Fase Global vs. Fase Relatif:** Faktor $e^{i\gamma}$ yang mengalikan seluruh vektor adalah **fase global** dan tidak mengubah probabilitas apa pun. Selisih sudut fase antar komponen dalam satu vektor adalah **fase relatif** dan memiliki efek fisis nyata.
- **Keadaan Murni vs. Keadaan Campuran:** **Keadaan murni** dinyatakan oleh satu vektor keadaan $|\psi\rangle$ dengan koherensi fase penuh, sedangkan **keadaan campuran** mencerminkan ketidaktahuan statistik klasik atas beberapa keadaan murni atau keadaan subsistem dari pasangan terbelit.

## Penjelasan Bilangan Kompleks

Bilangan kompleks ditulis sebagai $z = x + iy$, dengan $x$ sebagai bagian riil, $y$ sebagai bagian imajiner, dan $i = \sqrt{-1}$ sehingga $i^2 = -1$. Dua operasi terpenting dalam mekanika kuantum adalah:
- **Konjugasi kompleks ($z^*$):** Membalik tanda bagian imajiner, yaitu $z^* = x - iy$. Contoh: $(3 + 4i)^* = 3 - 4i$ dan $(4i)^* = -4i$.
- **Kuadrat modulus ($|z|^2$):** Didefinisikan sebagai $|z|^2 = z^* z = (x - iy)(x + iy) = x^2 + y^2$, yang selalu berupa bilangan riil non-negatif.
- **Bentuk polar:** $z = r e^{i\phi} = r(\cos\phi + i\sin\phi)$, dengan $r = |z|$ dan sudut fase $\phi = \arg(z)$.

## Penjelasan Notasi Kuantum

Notasi bra-ket diperkenalkan oleh Paul Dirac agar aljabar vektor kuantum ringkas dan bebas dari pilihan koordinat tertentu. Untuk sistem dua tingkat dengan basis komputasi standar:
$$|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad |1\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}.$$
Sembarang keadaan dua tingkat ditulis $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{pmatrix} \alpha \\ \beta \end{pmatrix}$, sedangkan bra pasangannya adalah $\langle\psi| = \begin{pmatrix} \alpha^* & \beta^* \end{pmatrix}$. Untuk sistem dua tingkat ganda (4 dimensi), kita menggunakan konvensi urutan basis standar $|00\rangle, |01\rangle, |10\rangle, |11\rangle$.

## Analogi dengan Batasan yang Jelas

Anda dapat membayangkan vektor keadaan seperti anak panah berpanjang satuan (radius 1) pada suatu ruang abstrak, mirip panah penunjuk arah pada kompas 2D. Namun, **analogi ini memiliki batasan penting**:
1. Komponen vektor kuantum adalah bilangan kompleks, bukan sekadar koordinat $(x, y)$ riil di ruang sehari-hari.
2. Dua keadaan basis ortogonal $|0\rangle$ dan $|1\rangle$ memang tegak lurus dalam ruang Hilbert $\mathbb{C}^2$, tetapi arahnya tidak berarti lokasi fisik "utara" atau "timur" sebuah partikel.
3. Jangan membayangkan elektron dengan spin-1/2 sebagai kelereng kecil yang benar-benar berputar pada porosnya; analogi bola berputar gagal secara fisis karena spin adalah derajat kebebasan kuantum intrinsik.

## Penjelasan Persamaan Matematis

1. **Ekspansi Basis:** $|\psi\rangle = \sum_{k=0}^{d-1} c_k |k\rangle$ menyatakan keadaan sebagai kombinasi linear keadaan basis ortonormal.
2. **Hasil Kali Dalam Dirac:** $\langle\phi|\psi\rangle = \sum_{k=0}^{d-1} \phi_k^* \psi_k$. Konjugasi kompleks pada vektor kiri ($\langle\phi|$) memastikan bahwa $\langle\psi|\psi\rangle = \sum_k |c_k|^2 \ge 0$.
3. **Syarat Normalisasi:** $\langle\psi|\psi\rangle = \sum_{k=0}^{d-1} |c_k|^2 = 1$. Jika suatu vektor tak-nol $|\tilde{\psi}\rangle$ belum ternormalisasi, kita membaginya dengan norma $\|\tilde{\psi}\| = \sqrt{\langle\tilde{\psi}|\tilde{\psi}\rangle}$.
4. **Invariansi Fase Global:** Jika $|\psi'\rangle = e^{i\gamma}|\psi\rangle$, maka $|\langle\phi|\psi'\rangle|^2 = |e^{i\gamma}|^2 |\langle\phi|\psi\rangle|^2 = 1 \cdot |\langle\phi|\psi\rangle|^2$, sehingga semua probabilitas pengukuran identik.

## Contoh Perhitungan Langkah demi Langkah

**Contoh 1 (Normalisasi dan Probabilitas):** Diberikan vektor tak-ternormalisasi $|\tilde{\psi}\rangle = 3|0\rangle + 4i|1\rangle$.
- **Langkah 1:** Hitung kuadrat norma: $\|\tilde{\psi}\|^2 = |3|^2 + |4i|^2 = 9 + 16 = 25$, sehingga $\|\tilde{\psi}\| = 5$.
- **Langkah 2:** Bagi setiap komponen dengan 5: $|\psi\rangle = \frac{3}{5}|0\rangle + \frac{4i}{5}|1\rangle = 0{,}6|0\rangle + 0{,}8i|1\rangle$.
- **Langkah 3:** Hitung probabilitas basis komputasi: $P(0) = |0{,}6|^2 = 0{,}36$ dan $P(1) = |0{,}8i|^2 = 0{,}64$. Jumlahnya 0,36 + 0,64 = 1,00.
- **Langkah 4:** Hitung fase relatif: $\arg(0{,}8i) - \arg(0{,}6) = \frac{\pi}{2} - 0 = \frac{\pi}{2}$ rad.

**Contoh 2 (Uji Ortogonalitas Kompleks):** Periksa apakah $|\phi\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}i \\ 1\end{pmatrix}$ dan $|\psi\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 \\ i\end{pmatrix}$ ortogonal.
- **Langkah 1:** Bentuk bra $\langle\phi| = \frac{1}{\sqrt{2}}\begin{pmatrix}-i & 1\end{pmatrix}$ (perhatikan $i^* = -i$).
- **Langkah 2:** Hitung $\langle\phi|\psi\rangle = \frac{1}{2}((-i)(1) + (1)(i)) = \frac{-i + i}{2} = 0$. Karena hasilnya 0, kedua keadaan ortogonal.

## Hubungan dengan Matematika, Fisika, dan Kimia

- **Matematika:** Memperluas konsep probabilitas diskrit (jumlah probabilitas = 1) ke ruang vektor kompleks bernorma $L^2$ dengan aljabar konjugasi dan hasil kali dalam.
- **Fisika:** Eksperimen Stern–Gerlach (1922) membuktikan bahwa momen magnetik atom perak terkuantisasi menjadi dua keadaan diskrit dalam medan magnet tak homogen, bukan kontinu seperti prediksi fisika klasik.
- **Kimia:** Orbital elektron pada atom (seperti 1s, 2s, 2p pada hidrogen) adalah contoh nyata keadaan kuantum diskrit yang saling ortogonal; loncatan antar keadaan energi inilah yang menghasilkan spektrum garis atom.

## Kesalahan Pemahaman Umum

1. **Mengira $|0\rangle$ adalah vektor nol $\mathbf{0}$:** Salah. $|0\rangle = (1,0)^T$ memiliki norma 1 dan merupakan keadaan fisik sah, sedangkan vektor nol $(0,0)^T$ memiliki norma 0 dan tidak merepresentasikan sistem fisik apa pun.
2. **Mengira keadaan kuantum hanyalah daftar probabilitas klasik:** Salah. $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ dan $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$ punya probabilitas basis komputasi sama persis (0,5; 0,5), tetapi fase relatifnya berbeda $\pi$ sehingga perilaku interferensinya berlawanan.
3. **Lupa melakukan konjugasi kompleks pada bra:** Mengabaikan konjugasi menghasilkan norma negatif atau nol untuk vektor kompleks tak-nol dan melanggar aturan probabilitas.

## Latihan Konseptual

1. Mengapa mengalikan vektor keadaan $|\psi\rangle$ dengan $-1$ atau $i$ tidak mengubah hasil eksperimen apa pun, sedangkan mengubah tanda salah satu komponen pada $\frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ menjadi $\frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$ menghasilkan keadaan yang berbeda secara fisis?
2. Jelaskan mengapa vektor $\begin{pmatrix} 0{,}5 \\ 0{,}5 \end{pmatrix}$ valid sebagai distribusi probabilitas klasik, tetapi **tidak valid** sebagai vektor keadaan kuantum ternormalisasi.

## Latihan Numerik

1. Normalisasikan vektor $|\tilde{\chi}\rangle = (1 + i)|0\rangle + \sqrt{2}|1\rangle$, lalu tentukan probabilitas $P(0)$ dan $P(1)$.
2. Hitung hasil kali dalam $\langle +i | + \rangle$ untuk $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$ dan $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, serta hitung $|\langle +i | + \rangle|^2$.

## Jawaban dan Pembahasan

- **Konseptual 1:** Faktor $-1 = e^{i\pi}$ atau $i = e^{i\pi/2}$ yang mengalikan seluruh ket adalah **fase global**; modulus kuadratnya $|e^{i\gamma}|^2 = 1$ sehingga semua probabilitas $|\langle\phi|\psi\rangle|^2$ tetap sama. Sebaliknya, mengganti tanda hanya pada $|1\rangle$ mengubah **fase relatif** sebesar $\pi$, sehingga $\langle +|-\rangle = 0$ (keduanya saling ortogonal).
- **Konseptual 2:** Untuk distribusi probabilitas klasik, jumlah elemennya 0,5 + 0,5 = 1 (norma $L^1$). Untuk keadaan kuantum, syaratnya adalah norma $L^2$: $|0{,}5|^2 + |0{,}5|^2 = 0{,}25 + 0{,}25 = 0{,}5 \neq 1$.
- **Numerik 1:** $|1+i|^2 = 1^2 + 1^2 = 2$ dan $|\sqrt{2}|^2 = 2$, sehingga $\|\tilde{\chi}\|^2 = 2 + 2 = 4$ dan $\|\tilde{\chi}\| = 2$. Keadaan ternormalisasi adalah $|\chi\rangle = \frac{1+i}{2}|0\rangle + \frac{\sqrt{2}}{2}|1\rangle$. Probabilitasnya $P(0) = \left|\frac{1+i}{2}\right|^2 = \frac{2}{4} = 0{,}5$ dan $P(1) = \left|\frac{\sqrt{2}}{2}\right|^2 = 0{,}5$.
- **Numerik 2:** $\langle +i| = \frac{1}{\sqrt{2}}(1, -i)$, sehingga $\langle +i|+\rangle = \frac{1}{2}(1\cdot 1 + (-i)\cdot 1) = \frac{1 - i}{2} = 0{,}5 - 0{,}5i$. Kuadrat modulusnya adalah $|\langle +i|+\rangle|^2 = (0{,}5)^2 + (-0{,}5)^2 = 0{,}5$.

## Kesimpulan

Keadaan kuantum murni berdimensi hingga direpresentasikan oleh vektor kolom kompleks bernorma satu dalam ruang Hilbert. Penggunaan konjugasi kompleks dalam hasil kali dalam Dirac menjamin probabilitas bernilai riil non-negatif dan berjumlah satu, sementara fase relatif membedakan keadaan kuantum koheren dari sekadar ketidaktahuan probabilistik klasik.
