
#include <iostream>
#include <fstream>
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

int main(int argc, char* argv[])
{

	int N = (argc > 1) ? std::atoi(argv[1]) : 2;
	int blockX = (argc > 2) ? std::atoi(argv[2]) : 16;
	int blockY = (argc > 3) ? std::atoi(argv[3]) : 16;

	Matrix A;
	Matrix B;

	std::ifstream InFile_1(L"C:\\Users\\Артём\\source\\repos\\lab_pp_2kurs\\laba1\\input1.txt");
	if (!InFile_1.is_open())
	{
		std::cerr << "Error: failed to open the first file!" << std::endl;
		return 1;
	}
	A.N = N;
	A.data = new double[A.N * A.N];
	for (int i = 0; i < A.N * A.N; i++)
	{
		InFile_1 >> A.data[i];
	}
	InFile_1.close();

	std::ifstream InFile_2(L"C:\\Users\\Артём\\source\\repos\\lab_pp_2kurs\\laba1\\input2.txt");
	if (!InFile_2.is_open())
	{
		std::cerr << "Error: failed to open the second file!" << std::endl;
		return 1;
	}
	B.N = N;
	B.data = new double[B.N * B.N];
	for (int i = 0; i < B.N * B.N; i++)
	{
		InFile_2 >> B.data[i];
	}
	InFile_2.close();

	Matrix C;
	C.N = N;
	C.data = new double[C.N * C.N];

	size_t bytes = static_cast<size_t>(N) * N * sizeof(double);

	double* d_A = nullptr;
	double* d_B = nullptr;
	double* d_C = nullptr;
	cudaMalloc(&d_A, bytes);
	cudaMalloc(&d_B, bytes);
	cudaMalloc(&d_C, bytes);

	dim3 threadsPerBlock(blockX, blockY);
	dim3 numBlocks((N + blockX - 1) / blockX, (N + blockY - 1) / blockY);

	auto total_start = std::chrono::high_resolution_clock::now();
	cudaMemcpy(d_A, A.data, bytes, cudaMemcpyHostToDevice);
	cudaMemcpy(d_B, B.data, bytes, cudaMemcpyHostToDevice);

	cudaEvent_t kernel_start, kernel_stop;
	cudaEventCreate(&kernel_start);
	cudaEventCreate(&kernel_stop);

	cudaEventRecord(kernel_start);
	mulMatrixKernel << <numBlocks, threadsPerBlock >> > (d_A, d_B, d_C, N);
	cudaEventRecord(kernel_stop);

	cudaError_t err = cudaGetLastError();
	if (err != cudaSuccess)
	{
		std::cerr << "CUDA kernel error: " << cudaGetErrorString(err) << std::endl;
		return 1;
	}
	cudaEventSynchronize(kernel_stop);

	float kernel_ms = 0.0f;
	cudaEventElapsedTime(&kernel_ms, kernel_start, kernel_stop);

	cudaMemcpy(C.data, d_C, bytes, cudaMemcpyDeviceToHost);
	auto total_end = std::chrono::high_resolution_clock::now();

	std::chrono::duration<double> total_duration = total_end - total_start;

	std::cout << "N: " << N
		<< " | Block: " << blockX << "x" << blockY
		<< " | Grid: " << numBlocks.x << "x" << numBlocks.y << std::endl;
	std::cout << "Kernel time: " << kernel_ms / 1000.0 << " seconds" << std::endl;
	std::cout << "Total time (with copy): " << total_duration.count() << " seconds" << std::endl;

	cudaEventDestroy(kernel_start);
	cudaEventDestroy(kernel_stop);
	cudaFree(d_A);
	cudaFree(d_B);
	cudaFree(d_C);

	std::ofstream OutFile(L"C:\\Users\\Артём\\source\\repos\\lab_pp_2kurs\\laba1\\output.txt");
	if (OutFile.is_open())
	{
		OutFile << "Volume (N): " << C.N << "\n\n";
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

	return 0;
}