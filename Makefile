# Makefile
all: clean assemble link run

run:
	./helloworld

link:
# 	gcc -o helloworld ./helloworld.o -nostdlib -Wall
# 	clang -o helloworld ./helloworld.o
# 	ld -o helloworld helloworld.o -static
	ld -o helloworld helloworld.o -lSystem -syslibroot `xcrun -sdk macosx --show-sdk-path` -e _start -arch arm64 

# 	gcc -o helloworld helloworld.o

# 	chmod +x helloworld
	wc -c ./helloworld

assemble:
	as -o helloworld.o helloworld.s -nostdlib
# 	clang -o helloworld.o helloworld.s -nostdlib
	
# 	clang -c -arch arm64 helloworld.s -o helloworld.o -nostdlib -Wall

clean:
	-rm -r ./helloworld
	-rm -r ./*.o

truncate_binary:
#   ELF specific
	# 52 header bytes + 32*3 program header bytes + 100 program bytes
	# 248 for elf
	 cat ./helloworld | head -c 5000 > tempelf && chmod +x tempelf && xxd ./tempelf && ./tempelf

run_script:
#    Only for ELF platforms! Works on my raspi
	 -rm ./myelf
	 ./src/main.py && xxd ./myelf && chmod +x ./myelf && ./myelf
	 wc -c ./myelf
	 
analyze:
	 gdb ./myelf -x ./gdb.txt

