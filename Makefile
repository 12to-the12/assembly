# Makefile
all: clean assemble link run

run:
	./helloworld

link:
	gcc -o helloworld ./helloworld.o -s -nostdlib -Wall
	wc -c ./helloworld

assemble:
	as -o ./helloworld.o helloworld.s

clean:
	-rm -r ./helloworld
	-rm -r ./*.o

truncate_binary:
	 cat ./myelf | head -c 250 > tempelf && xxd ./tempelf && ./tempelf

run_script:
	 rm ./myelf ;  ./src/main.py && xxd ./myelf && chmod +x ./myelf && ./myelf

