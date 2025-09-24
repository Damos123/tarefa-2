"""Funções utilitárias para contagem de primos.

Implementa a função `n_primos(n)` que retorna a quantidade de números primos
entre 2 e n (inclusive). Usa o Crivo de Eratóstenes para eficiência.
"""

import math


def n_primos(n: int) -> int:
	"""Retorna a quantidade de números primos entre 2 e n (inclusive).

	Parâmetros
	---------
	n : int
		Um inteiro maior ou igual a 2.

	Retorna
	-------
	int
		Quantidade de primos no intervalo [2, n].

	Levanta
	------
	TypeError se n não for int.
	ValueError se n < 2.
	"""
	if not isinstance(n, int):
		raise TypeError('n deve ser um inteiro')
	if n < 2:
		raise ValueError('n deve ser maior ou igual a 2')

	sieve = [True] * (n + 1)
	sieve[0:2] = [False, False]

	limit = math.isqrt(n)
	for i in range(2, limit + 1):
		if sieve[i]:
			start = i * i
			step = i
			# Marca múltiplos de i como não primos
			sieve[start:n+1:step] = [False] * (((n - start) // step) + 1)

	return sum(1 for is_prime in sieve[2:] if is_prime)


if __name__ == '__main__':
	# Testes simples com os exemplos do enunciado
	casos = [(2, 1), (4, 2), (121, 30)]
	for entrada, esperado in casos:
		resultado = n_primos(entrada)
		print(f'n_primos({entrada}) -> {resultado}')
		assert resultado == esperado, f'Para {entrada} esperado {esperado}, obteve {resultado}'

	print('Todos os testes passaram.')



