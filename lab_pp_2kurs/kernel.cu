#include <iostream>
#include <fstream>
#include <iomanip>
#include <vector>
#include <string>
#include <utility>
#include <chrono>
#include <cuda_runtime.h>
#include <device_launch_parameters.h>

struct Matrix
{
	int N;
	double* data;
	Matrix()
	{
		N = 0;
		data = nullptr;
	}
	~Matrix()
	{
		delete[] data;
	}
};

__global__ void mulMatrixKernel(const double* A, const double* B, double* C, int N)
{
	int row = blockIdx.y * blockDim.y + threadIdx.y;
	int col = blockIdx.x * blockDim.x + threadIdx.x;

	if (row < N && col < N)
	{
		double sum = 0.0;
		for (int k = 0; k < N; k++)
		{
			sum += A[row * N + k] * B[k * N + col];
		}
		C[row * N + col] = sum;
	}
}

double multiplyOnGPU(const Matrix& A, const Matrix& B, Matrix& C, int blockX, int blockY)
{
	int N = C.N;
	size_t bytes = static_cast<size_t>(N) * N * sizeof(double);

	double* d_A = nullptr;
	double* d_B = nullptr;
	double* d_C = nullptr;
	cudaMalloc(&d_A, bytes);
	cudaMalloc(&d_B, bytes);
	cudaMalloc(&d_C, bytes);

	dim3 threadsPerBlock(blockX, blockY);
	dim3 numBlocks((N + blockX - 1) / blockX, (N + blockY - 1) / blockY);

	auto start_time = std::chrono::high_resolution_clock::now();

	cudaMemcpy(d_A, A.data, bytes, cudaMemcpyHostToDevice);
	cudaMemcpy(d_B, B.data, bytes, cudaMemcpyHostToDevice);

	mulMatrixKernel << <numBlocks, threadsPerBlock >> > (d_A, d_B, d_C, N);
	cudaError_t err = cudaGetLastError();
	if (err != cudaSuccess)
	{
		std::cerr << "CUDA kernel error: " << cudaGetErrorString(err) << std::endl;
	}
	cudaDeviceSynchronize();

	cudaMemcpy(C.data, d_C, bytes, cudaMemcpyDeviceToHost);

	auto end_time = std::chrono::high_resolution_clock::now();
	std::chrono::duration<double> duration = end_time - start_time;

	cudaFree(d_A);
	cudaFree(d_B);
	cudaFree(d_C);

	return duration.count();
}

int main()
{
	std::wstring folder = L"C:\\Users\\Артём\\source\\repos\\laba_pp_2kurs\\laba4\\";
	std::vector<int> sizes = { 200, 400, 800, 1200, 1600, 2000 };
	std::vector<std::pair<int, int>> blocks = {
		{ 8, 8 },
		{ 16, 16 },
		{ 32, 32 },
		{ 32, 8 },
		{ 8, 32 }
	};

	{
		Matrix wA, wB, wC;
		wA.N = wB.N = wC.N = 16;
		wA.data = new double[256]();
		wB.data = new double[256]();
		wC.data = new double[256]();
		multiplyOnGPU(wA, wB, wC, 16, 16);
	}

	std::vector<std::vector<double>> times(blocks.size(), std::vector<double>(sizes.size(), 0.0));

	for (size_t s = 0; s < sizes.size(); s++)
	{
		int N = sizes[s];
		std::cout << "Reading matrices " << N << "x" << N << "..." << std::endl;

		Matrix A, B, C;
		A.N = B.N = C.N = N;
		A.data = new double[N * N];
		B.data = new double[N * N];
		C.data = new double[N * N];

		std::ifstream InFile_1(folder + L"A_" + std::to_wstring(N) + L".txt");
		if (!InFile_1.is_open())
		{
			std::cerr << "Error: failed to open A_" << N << ".txt!" << std::endl;
			return 1;
		}
		for (int i = 0; i < N * N; i++) InFile_1 >> A.data[i];
		InFile_1.close();

		std::ifstream InFile_2(folder + L"B_" + std::to_wstring(N) + L".txt");
		if (!InFile_2.is_open())
		{
			std::cerr << "Error: failed to open B_" << N << ".txt!" << std::endl;
			return 1;
		}
		for (int i = 0; i < N * N; i++) InFile_2 >> B.data[i];
		InFile_2.close();
		multiplyOnGPU(A, B, C, 16, 16);
		const int REPEATS = 3;
		for (size_t b = 0; b < blocks.size(); b++)
		{
			double sum_time = 0.0;
			for (int r = 0; r < REPEATS; r++)
			{
				sum_time += multiplyOnGPU(A, B, C, blocks[b].first, blocks[b].second);
			}
			times[b][s] = sum_time / REPEATS;
		}

		std::ofstream OutFile(folder + L"C_" + std::to_wstring(N) + L".txt");
		if (OutFile.is_open())
		{
			OutFile << "Volume (N): " << C.N << "\n\n";
			OutFile << std::fixed << std::setprecision(4);
			for (int i = 0; i < C.N; i++)
			{
				for (int j = 0; j < C.N; j++)
				{
					OutFile << C.data[i * C.N + j] << "\t";
				}
				OutFile << "\n";
			}
			OutFile.close();
		}
	}

	std::ofstream ResFile(folder + L"results_laba4.txt");
	if (!ResFile.is_open())
	{
		std::cerr << "Error: failed to create results_laba4.txt!" << std::endl;
		return 1;
	}

	ResFile << "Laba 4\n";
	std::cout << "\nLaba 4\n";

	for (size_t b = 0; b < blocks.size(); b++)
	{
		int bx = blocks[b].first;
		int by = blocks[b].second;

		for (size_t s = 0; s < sizes.size(); s++)
		{
			int N = sizes[s];
			std::string line = "Test " + std::to_string(s + 1)
				+ ": Matrix " + std::to_string(N) + "x" + std::to_string(N)
				+ ", block " + std::to_string(bx) + "x" + std::to_string(by)
				+ ", Lead time " + std::to_string(times[b][s]) + "seconds\n";

			ResFile << line;
			std::cout << line;
		}

		if (b + 1 < blocks.size())
		{
			ResFile << "\n";
			std::cout << "\n";
		}
	}

	ResFile.close();
	std::cout << "\nDone!" << std::endl;
	return 0;
}