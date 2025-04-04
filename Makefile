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
	# 52 header bytes + 32*3 program header bytes + 100 program bytes
	 cat ./myelf | head -c 248 > tempelf && xxd ./tempelf && ./tempelf

run_script:
	 -rm ./myelf
	 ./src/main.py && xxd ./myelf && chmod +x ./myelf && ./myelf
	 wc -c ./myelf
analyze:
	 gdb ./myelf -x ./gdb.txt

