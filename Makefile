# Makefile
all: clean assemble link run

run:
	./helloworld

link:
	ld -o ./helloworld ./helloworld.o
link_small:
	gcc -o helloworld ./helloworld.o -s -nostdlib -Wall
	wc -c ./helloworld

assemble:
	as -o ./helloworld.o helloworld.s

clean:
	-rm -r ./helloworld
	-rm -r ./*.o
