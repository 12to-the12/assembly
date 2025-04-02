#!/usr/bin/python
"""
we can do away with section headers entirely for executables
"""
print("STARTING ELF MAKER")
elf = b""
program_pointer = 0

def set_program_pointer(location=None):
    global program_pointer, elf
    if not location:
        location = len(elf)
    program_pointer = location

def get_program_pointer():
    return program_pointer

def hex_to_little_endian_word(hex_num):
    byte_1 = hex_num%(1<<8) # our number modded over 256
    byte_2 = (hex_num>>8)%(1<<8) # our number modded over space in 2 bytes
    byte_3 = (hex_num>>16)%(1<<8)
    byte_4 = (hex_num>>24)%(1<<8)
    out =  f"{byte_1:02x} {byte_2:02x} {byte_3:02x} {byte_4:02x}"
    return out

def word(hex_num):
    appendbytes(hex_to_little_endian_word(hex_num))

def hex_to_little_endian_half_word(hex_num):
    byte_1 = hex_num%(1<<(8*1))
    byte_2 = (hex_num>>8)%(1<<(8*2))
    return f"{byte_1:02x} {byte_2:02x}"

def half_word(hex_num):
    appendbytes(hex_to_little_endian_half_word(hex_num))

def word_to_number(i):
    global elf
    return (elf[i])+(elf[i+1]<<8)+(elf[i+2]<<16)+(elf[i+3]<<24)

def half_to_number(i):
    global elf
    return (elf[i])+(elf[i+1]<<8)

def appendbytes(hex_string):
    global elf
    elf += bytearray.fromhex(hex_string)

def padding(byte_count):
    global elf
    byte_string = (byte_count//4)*"DEADBEEF"
    if byte_count%4!=0:
        byte_string += (byte_count%4)*"DD"
    elf += bytearray.fromhex(byte_string)

def whereami(tag=""):
    global elf
    location = len(elf)
    if tag:
        print(f"{tag}:  ",end="") 
    print(f"{hex(location)}")







def elf_header(exec_start_position=0x100b8):
    print("writing elf header...")
    
    # magic number
    appendbytes("7F 45 4C 46")
    # 32 bits, little endian
    appendbytes("01 01")
    # version
    word(0x1)
    # padding
    padding(0x6)
    # this is an executable
    half_word(0x2)
    # this is an arm processor
    half_word(0x28)
    # e_version
    word(0x1)
    # execution start position
    word(exec_start_position)
    # e_phoff program headers offset
    word(0x34)
    # e_shoff section headers offset
    word(0x0)
    # e_flags
    padding(0x4)
    # elf header size
    half_word(0x34)
    # program header size
    half_word(0x20)
    # program header count
    half_word(0x2)
    # section header size
    half_word(0x0)
    # section header count
    half_word(0x0)
    # index of section header for the names section
    half_word(0x0)


def program_header(p_type=0x01, location_in_file:hex=None, addr:hex=None, size:hex=0x1):
    print("writing program header...")
    # p_type
    word(p_type)
    # where to read
    word(location_in_file)
    # virtual address location to load to
    word(addr)
    # physical address location
    word(addr)
    # size on file
    word(size)
    # size in memory
    word(size)
    # p_flags
    word(0x5) # readable and executable bit flags

    # weird alignment thing
    word(0x1)

def machine_code():
    global elf
    # former program header padding

    whereami("<program start>  ")
    set_program_pointer()


    appendbytes("0e20 a0e3") # mov r2, #0xe
    whereami("<ldr> ")
    appendbytes("2010 9fe5") # ldr r1, [pc, #0x20]
    appendbytes("0470 a0e3") # r7, #4
    appendbytes("0930 a0e3") # r3, #9
    appendbytes("0100 a0e3") # r0, #1
    appendbytes("0000 00ef") # svc #0
    appendbytes("0130 53e2 ") # subs r3, r3, #1
    whereami("<jump> ")

    appendbytes("fbff ffca") # bgt #0x18
    appendbytes("0000 a0e3") # mov r0, #0
    appendbytes("0170 a0e3") # r7, #1
    appendbytes("0000 00ef") # svc #0

    # a jump?
    word(0x000110a4)


    whereami("<data>  ")
    # Hello, W
    appendbytes("4865 6c6c 6f2c 2077")
    # orld!\n
    appendbytes("6f72 6c64 210a DEAD")




if __name__=="__main__":
    elf_header(exec_start_position=0x10074)
    program_header(location_in_file=0x0,addr=0x10000)
    #program_header(location_in_file=0x1,addr=0x10001)
    # this is the data segment
    program_header(location_in_file=0xa4,addr=0x0110a4)
    #program_header(location_in_file=0xe8,addr=0x0110e8)

    # former program header padding
    machine_code()

    with open("./myelf","wb") as file:
        file.write(elf)
