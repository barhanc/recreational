CC     = g++
STD    = c++20
CFLAGS = -std=$(STD) -Wall -Werror -Wpedantic -O2

d01:
	$(CC) $(CFLAGS) d01.cpp -o d01.out
d02:
	$(CC) $(CFLAGS) d02.cpp -o d02.out

all:
	make d01
	make d02


clean:
	rm -rf *.out