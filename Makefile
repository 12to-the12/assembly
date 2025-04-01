# Makefile
all: clean assemble link run

run:
	./helloworld

link:
	ld -o ./helloworld ./helloworld.o

assemble:
	as -o ./helloworld.o helloworld.s

clean:
	-rm -r ./helloworld
	-rm -r ./*.o
