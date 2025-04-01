# Makefile
all: clean run

run: helloworld
	./helloworld

helloworld: helloworld.o
	ld -o $@ $+

helloworld.o : helloworld.s
	as -o $@ $<

clean:
	-rm -r ./helloworld
	-rm -r ./*.o
