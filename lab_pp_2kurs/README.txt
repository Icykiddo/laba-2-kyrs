Laba 1
Test 1. Lead time: 2e-07seconds
Test 2. Lead time: 3e-07seconds
Test 3. Lead time: 4e-07seconds
Matrix 1: 2 4
          5 8

Matrix 2: 6 9
          1 4

Matrix final: 16 34
              38 77
Matrix dimension(N): 2

C:\Users\Артём\source\repos\lab_pp_2kurs\laba1>py verify.py
Чтение исходных файлов...

УСПЕХ: Верификация пройдена!

Laba 2
Test 1: Matrix 200x200, treads 1, Lead time 0.0155938seconds
Test 2: Matrix 400x400, treads 1, Lead time 0.128071seconds
Test 3: Matrix 800x800, treads 1, Lead time 0.981306seconds
Test 4: Matrix 1200x1200, treads 1, Lead time 3.35806seconds
Test 5: Matrix 1600x1600, treads 1, Lead time 8.02234seconds

Test 1: Matrix 200x200, treads 2, Lead time 0.0154602seconds
Test 2: Matrix 400x400, treads 2, Lead time 0.138539seconds
Test 3: Matrix 800x800, treads 2, Lead time 1.00898seconds
Test 4: Matrix 1200x1200, treads 2, Lead time 3.31967seconds
Test 5: Matrix 1600x1600, treads 2, Lead time 7.95575seconds

Test 1: Matrix 200x200, treads 4, Lead time 0.0156163seconds
Test 2: Matrix 400x400, treads 4, Lead time 0.148697seconds
Test 3: Matrix 800x800, treads 4, Lead time 0.998552seconds
Test 4: Matrix 1200x1200, treads 4, Lead time 3.39516seconds
Test 5: Matrix 1600x1600, treads 4, Lead time 7.96815seconds

Test 1: Matrix 200x200, treads 8, Lead time 0.0169954seconds
Test 2: Matrix 400x400, treads 8, Lead time 0.151706seconds
Test 3: Matrix 800x800, treads 8, Lead time 0.98992seconds
Test 4: Matrix 1200x1200, treads 8, Lead time 3.35763seconds
Test 5: Matrix 1600x1600, treads 8, Lead time 8.12524seconds

2)             Модифицировать программу из л/р №1 для параллельной работы по технологии OpenMP.  Провести серию экспериментов с разным количеством потоков (1, 2, 4, 8 и т.д.), разными размерами матриц (примерно 200, 400, 800, 1200, 1600, 2000), с разным количеством вычислительных ядер при наличии технической возможности (1, 2, 4, 8 и т.д. ), иначе использовать фиксированное существующее количество вычислительных ядер, например 4.

Laba 4
Test 1: Matrix 200x200, block 8x8, Lead time 0.000354seconds
Test 2: Matrix 400x400, block 8x8, Lead time 0.001454seconds
Test 3: Matrix 800x800, block 8x8, Lead time 0.007121seconds
Test 4: Matrix 1200x1200, block 8x8, Lead time 0.018049seconds
Test 5: Matrix 1600x1600, block 8x8, Lead time 0.040458seconds
Test 6: Matrix 2000x2000, block 8x8, Lead time 0.072514seconds

Test 1: Matrix 200x200, block 16x16, Lead time 0.000356seconds
Test 2: Matrix 400x400, block 16x16, Lead time 0.001200seconds
Test 3: Matrix 800x800, block 16x16, Lead time 0.006597seconds
Test 4: Matrix 1200x1200, block 16x16, Lead time 0.018146seconds
Test 5: Matrix 1600x1600, block 16x16, Lead time 0.039756seconds
Test 6: Matrix 2000x2000, block 16x16, Lead time 0.068176seconds

Test 1: Matrix 200x200, block 32x32, Lead time 0.000523seconds
Test 2: Matrix 400x400, block 32x32, Lead time 0.001295seconds
Test 3: Matrix 800x800, block 32x32, Lead time 0.006967seconds
Test 4: Matrix 1200x1200, block 32x32, Lead time 0.016819seconds
Test 5: Matrix 1600x1600, block 32x32, Lead time 0.036383seconds
Test 6: Matrix 2000x2000, block 32x32, Lead time 0.067850seconds

Test 1: Matrix 200x200, block 32x8, Lead time 0.000411seconds
Test 2: Matrix 400x400, block 32x8, Lead time 0.001247seconds
Test 3: Matrix 800x800, block 32x8, Lead time 0.006403seconds
Test 4: Matrix 1200x1200, block 32x8, Lead time 0.016734seconds
Test 5: Matrix 1600x1600, block 32x8, Lead time 0.037026seconds
Test 6: Matrix 2000x2000, block 32x8, Lead time 0.069760seconds

Test 1: Matrix 200x200, block 8x32, Lead time 0.000354seconds
Test 2: Matrix 400x400, block 8x32, Lead time 0.001284seconds
Test 3: Matrix 800x800, block 8x32, Lead time 0.007461seconds
Test 4: Matrix 1200x1200, block 8x32, Lead time 0.016785seconds
Test 5: Matrix 1600x1600, block 8x32, Lead time 0.036328seconds
Test 6: Matrix 2000x2000, block 8x32, Lead time 0.067879seconds

Lab 5
                                Test 1

[mandelbrot serial]:            [280.249] ms
Wrote image file mandelbrot-serial.ppm
[Thread 0]: 57.879 ms
[Thread 2]: 59.508 ms
[Thread 1]: 175.927 ms
[Thread 0]: 57.925 ms
[Thread 2]: 59.580 ms
[Thread 1]: 178.137 ms
[Thread 0]: 59.443 ms
[Thread 2]: 59.842 ms
[Thread 1]: 175.254 ms
[Thread 0]: 56.946 ms
[Thread 2]: 57.391 ms
[Thread 1]: 174.780 ms
[Thread 0]: 56.258 ms
[Thread 2]: 56.947 ms
[Thread 1]: 174.880 ms
[mandelbrot thread]:            [175.043] ms
Wrote image file mandelbrot-thread.ppm
                                (1.60x speedup from 3 threads)

[mandelbrot serial]:            [158.570] ms
Wrote image file mandelbrot-serial.ppm
[Thread 2]: 41.868 ms
[Thread 1]: 45.131 ms
[Thread 0]: 74.361 ms
[Thread 2]: 42.796 ms
[Thread 1]: 46.107 ms
[Thread 0]: 75.614 ms
[Thread 2]: 41.738 ms
[Thread 1]: 45.338 ms
[Thread 0]: 74.205 ms
[Thread 2]: 41.975 ms
[Thread 1]: 46.422 ms
[Thread 0]: 74.396 ms
[Thread 2]: 43.462 ms
[Thread 1]: 46.594 ms
[Thread 0]: 73.700 ms
[mandelbrot thread]:            [73.807] ms
Wrote image file mandelbrot-thread.ppm
                                (2.15x speedup from 3 threads)

--- threads = 2 ---
[mandelbrot serial]:            [280.919] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [141.031] ms
Wrote image file mandelbrot-thread.ppm
                                (1.99x speedup from 2 threads)
--- threads = 3 ---
[mandelbrot serial]:            [284.839] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [172.485] ms
Wrote image file mandelbrot-thread.ppm
                                (1.65x speedup from 3 threads)
--- threads = 4 ---
[mandelbrot serial]:            [284.193] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [115.571] ms
Wrote image file mandelbrot-thread.ppm
                                (2.46x speedup from 4 threads)
--- threads = 5 ---
[mandelbrot serial]:            [279.996] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [114.415] ms
Wrote image file mandelbrot-thread.ppm
                                (2.45x speedup from 5 threads)
--- threads = 6 ---
[mandelbrot serial]:            [281.379] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [87.773] ms
Wrote image file mandelbrot-thread.ppm
                                (3.21x speedup from 6 threads)
--- threads = 7 ---
[mandelbrot serial]:            [279.371] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [83.231] ms
Wrote image file mandelbrot-thread.ppm
                                (3.36x speedup from 7 threads)
--- threads = 8 ---
[mandelbrot serial]:            [283.138] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [70.164] ms
Wrote image file mandelbrot-thread.ppm
                                (4.04x speedup from 8 threads)
--- threads = 12 ---
[mandelbrot serial]:            [283.720] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [51.318] ms
Wrote image file mandelbrot-thread.ppm
                                (5.53x speedup from 12 threads)
--- threads = 16 ---
[mandelbrot serial]:            [283.278] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [39.566] ms
Wrote image file mandelbrot-thread.ppm
                                (7.16x speedup from 16 threads)


--- threads = 2 ---
[mandelbrot serial]:            [159.284] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [94.774] ms
Wrote image file mandelbrot-thread.ppm
                                (1.68x speedup from 2 threads)
--- threads = 3 ---
[mandelbrot serial]:            [157.728] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [73.420] ms
Wrote image file mandelbrot-thread.ppm
                                (2.15x speedup from 3 threads)
--- threads = 4 ---
[mandelbrot serial]:            [156.568] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [63.014] ms
Wrote image file mandelbrot-thread.ppm
                                (2.48x speedup from 4 threads)
--- threads = 5 ---
[mandelbrot serial]:            [158.826] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [54.725] ms
Wrote image file mandelbrot-thread.ppm
                                (2.90x speedup from 5 threads)
--- threads = 6 ---
[mandelbrot serial]:            [158.797] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [47.317] ms
Wrote image file mandelbrot-thread.ppm
                                (3.36x speedup from 6 threads)
--- threads = 7 ---
[mandelbrot serial]:            [158.644] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [42.558] ms
Wrote image file mandelbrot-thread.ppm
                                (3.73x speedup from 7 threads)
--- threads = 8 ---
[mandelbrot serial]:            [158.059] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [39.351] ms
Wrote image file mandelbrot-thread.ppm
                                (4.02x speedup from 8 threads)
--- threads = 12 ---
[mandelbrot serial]:            [157.198] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [28.779] ms
Wrote image file mandelbrot-thread.ppm
                                (5.46x speedup from 12 threads)
--- threads = 16 ---
[mandelbrot serial]:            [158.247] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [21.997] ms
Wrote image file mandelbrot-thread.ppm
                                (7.19x speedup from 16 threads)

                                Test 2
[mandelbrot serial]:            [279.975] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [173.499] ms
Wrote image file mandelbrot-thread.ppm
                                (1.61x speedup from 3 threads)

[mandelbrot serial]:            [159.866] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [72.528] ms
Wrote image file mandelbrot-thread.ppm
                                (2.20x speedup from 3 threads)

--- threads = 2 ---
[mandelbrot serial]:            [279.169] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [140.078] ms
Wrote image file mandelbrot-thread.ppm
                                (1.99x speedup from 2 threads)
--- threads = 3 ---
[mandelbrot serial]:            [280.870] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [96.432] ms
Wrote image file mandelbrot-thread.ppm
                                (2.91x speedup from 3 threads)
--- threads = 4 ---
[mandelbrot serial]:            [283.747] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [73.353] ms
Wrote image file mandelbrot-thread.ppm
                                (3.87x speedup from 4 threads)
--- threads = 5 ---
[mandelbrot serial]:            [285.282] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [59.138] ms
Wrote image file mandelbrot-thread.ppm
                                (4.82x speedup from 5 threads)
--- threads = 6 ---
[mandelbrot serial]:            [283.161] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [52.156] ms
Wrote image file mandelbrot-thread.ppm
                                (5.43x speedup from 6 threads)
--- threads = 7 ---
[mandelbrot serial]:            [287.782] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [43.441] ms
Wrote image file mandelbrot-thread.ppm
                                (6.62x speedup from 7 threads)
--- threads = 8 ---
[mandelbrot serial]:            [284.300] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [41.970] ms
Wrote image file mandelbrot-thread.ppm
                                (6.77x speedup from 8 threads)
--- threads = 12 ---
[mandelbrot serial]:            [284.288] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [31.974] ms
Wrote image file mandelbrot-thread.ppm
                                (8.89x speedup from 12 threads)
--- threads = 16 ---
[mandelbrot serial]:            [278.868] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [24.947] ms
Wrote image file mandelbrot-thread.ppm
                                (11.18x speedup from 16 threads)


--- threads = 2 ---
[mandelbrot serial]:            [157.799] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [79.769] ms
Wrote image file mandelbrot-thread.ppm
                                (1.98x speedup from 2 threads)
--- threads = 3 ---
[mandelbrot serial]:            [158.132] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [53.273] ms
Wrote image file mandelbrot-thread.ppm
                                (2.97x speedup from 3 threads)
--- threads = 4 ---
[mandelbrot serial]:            [156.495] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [40.841] ms
Wrote image file mandelbrot-thread.ppm
                                (3.83x speedup from 4 threads)
--- threads = 5 ---
[mandelbrot serial]:            [155.186] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [33.316] ms
Wrote image file mandelbrot-thread.ppm
                                (4.66x speedup from 5 threads)
--- threads = 6 ---
[mandelbrot serial]:            [158.551] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [31.017] ms
Wrote image file mandelbrot-thread.ppm
                                (5.11x speedup from 6 threads)
--- threads = 7 ---
[mandelbrot serial]:            [157.899] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [26.462] ms
Wrote image file mandelbrot-thread.ppm
                                (5.97x speedup from 7 threads)
--- threads = 8 ---
[mandelbrot serial]:            [156.788] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [24.424] ms
Wrote image file mandelbrot-thread.ppm
                                (6.42x speedup from 8 threads)
--- threads = 12 ---
[mandelbrot serial]:            [158.507] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [17.463] ms
Wrote image file mandelbrot-thread.ppm
                                (9.08x speedup from 12 threads)
--- threads = 16 ---
[mandelbrot serial]:            [156.645] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [17.015] ms
Wrote image file mandelbrot-thread.ppm
                                (9.21x speedup from 16 threads)

800x600
[mandelbrot serial]:            [69.925] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [11.475] ms
Wrote image file mandelbrot-thread.ppm
                                (6.09x speedup from 8 threads)

1600x1200
[mandelbrot serial]:            [283.665] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [41.744] ms
Wrote image file mandelbrot-thread.ppm
                                (6.80x speedup from 8 threads)

2400x1800
[mandelbrot serial]:            [636.748] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [91.052] ms
Wrote image file mandelbrot-thread.ppm
                                (6.99x speedup from 8 threads)

3200x2400
[mandelbrot serial]:            [1123.707] ms
Wrote image file mandelbrot-serial.ppm
[mandelbrot thread]:            [159.768] ms
Wrote image file mandelbrot-thread.ppm
                                (7.03x speedup from 8 threads)
