#include <mpi.h>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <vector>
#include <string>
#include <algorithm>

bool loadMatrix(const std::string& filename, std::vector<double>& M, int N)
{
    std::ifstream file(filename);
    if (!file.is_open()) return false;
    M.resize(static_cast<size_t>(N) * N);
    for (size_t i = 0; i < M.size(); i++)
    {
        if (!(file >> M[i])) return false;
    }
    return true;
}

void saveMatrix(const std::string& filename, const std::vector<double>& M, int N, bool withHeader)
{
    std::ofstream file(filename);
    if (!file.is_open()) return;
    if (withHeader)
    {
        file << "Volume (N): " << N << "\n\n";
    }
    file << std::fixed << std::setprecision(4);
    for (int i = 0; i < N; i++)
    {
        for (int j = 0; j < N; j++)
        {
            file << M[static_cast<size_t>(i) * N + j] << (j + 1 < N ? "\t" : "");
        }
        file << "\n";
    }
}

int main(int argc, char** argv)
{
    MPI_Init(&argc, &argv);

    int rank = 0, size = 1;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    std::vector<int> sizes = { 200, 400, 800, 1200, 1600, 2000 };
    const int REPEATS = 3;

    if (rank == 0)
    {
        std::cout << "Laba 3 (MPI), procs = " << size << "\n";
    }

    for (size_t s = 0; s < sizes.size(); s++)
    {
        int N = sizes[s];
        size_t total = static_cast<size_t>(N) * N;

        std::vector<int> sendcounts(size), displs(size);
        int baseRows = N / size;
        int rem = N % size;
        int offset = 0;
        for (int p = 0; p < size; p++)
        {
            int rows = baseRows + (p < rem ? 1 : 0);
            sendcounts[p] = rows * N;
            displs[p] = offset;
            offset += rows * N;
        }

        int localRows = sendcounts[rank] / N;
        std::vector<double> localA(static_cast<size_t>(localRows) * N);
        std::vector<double> localC(static_cast<size_t>(localRows) * N, 0.0);
        std::vector<double> B(total);
        std::vector<double> A, C;

        if (rank == 0)
        {
            C.resize(total);
            bool loadedA = loadMatrix("A_" + std::to_string(N) + ".txt", A, N);
            bool loadedB = loadMatrix("B_" + std::to_string(N) + ".txt", B, N);

            if (!loadedA || !loadedB)
            {
                A.resize(total);
                for (int i = 0; i < N; i++)
                {
                    for (int j = 0; j < N; j++)
                    {
                        A[static_cast<size_t>(i) * N + j] = ((i * 17 + j * 31) % 200 - 100) * 0.1;
                        B[static_cast<size_t>(i) * N + j] = ((i * 13 + j * 29) % 200 - 100) * 0.1;
                    }
                }
                if (N == 200)
                {
                    saveMatrix("A_200.txt", A, N, false);
                    saveMatrix("B_200.txt", B, N, false);
                }
            }
        }

        double sumTime = 0.0;
        for (int r = 0; r < REPEATS; r++)
        {
            MPI_Barrier(MPI_COMM_WORLD);
            double tStart = MPI_Wtime();

            MPI_Bcast(B.data(), N * N, MPI_DOUBLE, 0, MPI_COMM_WORLD);
            MPI_Scatterv(rank == 0 ? A.data() : nullptr,
                sendcounts.data(), displs.data(), MPI_DOUBLE,
                localA.data(), sendcounts[rank], MPI_DOUBLE,
                0, MPI_COMM_WORLD);

            std::fill(localC.begin(), localC.end(), 0.0);
            for (int i = 0; i < localRows; i++)
            {
                for (int k = 0; k < N; k++)
                {
                    double aik = localA[static_cast<size_t>(i) * N + k];
                    const double* bRow = &B[static_cast<size_t>(k) * N];
                    double* cRow = &localC[static_cast<size_t>(i) * N];
                    for (int j = 0; j < N; j++)
                    {
                        cRow[j] += aik * bRow[j];
                    }
                }
            }

            MPI_Gatherv(localC.data(), sendcounts[rank], MPI_DOUBLE,
                rank == 0 ? C.data() : nullptr,
                sendcounts.data(), displs.data(), MPI_DOUBLE,
                0, MPI_COMM_WORLD);

            MPI_Barrier(MPI_COMM_WORLD);
            double tEnd = MPI_Wtime();
            sumTime += (tEnd - tStart);
        }

        if (rank == 0)
        {
            double avgTime = sumTime / REPEATS;
            std::cout << "Test " << (s + 1)
                << ": Matrix " << N << "x" << N
                << ", procs " << size
                << ", Lead time " << std::fixed << std::setprecision(6)
                << avgTime << "seconds\n";


            if (N == 200)
            {
                saveMatrix("C_200.txt", C, N, true);
            }
        }
    }

    MPI_Finalize();
    return 0;
}
