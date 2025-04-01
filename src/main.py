#!/usr/bin/python
"""
we can do away with section headers entirely for executables
"""
print("STARTING ELF MAKER")
elf = b""
def word_to_number(i):
    global elf
    return (elf[i])+(elf[i+1]<<8)+(elf[i+2]<<16)+(elf[i+3]<<24)
def half_to_number(i):
    global elf
    return (elf[i])+(elf[i+1]<<8)

def appendbytes(hex_string):
    global elf
    elf += bytearray.fromhex(hex_string)
def make_header():
    print("writing elf header...")
    
    # magic number
    appendbytes("7F 45 4C 46")
    # 32 bits, little endian
    appendbytes("01 01")
    # version
    appendbytes("01 00 00 00")
    # padding
    appendbytes("0000 0000 0000")



    # this is an executable
    appendbytes("02 00")
    # this is an arm processor
    appendbytes("28 00")
    # e_version
    appendbytes("01 00 00 00")
    # execution start position
    appendbytes("b8 00 01 00")
    #appendbytes("60 00 00 08")
    # e_phoff program headers offset
    appendbytes("34 00 00 00") # offset 52 bytes


    # e_shoff section headers offset
    appendbytes("4401 0000") # offset 324 bytes
    #appendbytes("0000 0000")
    # idk
    appendbytes("00 02")
    # idk
    appendbytes("00 05")
    # elf header size
    appendbytes("34 00") # 0x34 = 52 bytes
    # program header size
    appendbytes("20 00") # 0x20 = 32 bytes
    # program header count
    appendbytes("03 00") # 1 program headers
    # section header size
    appendbytes("28 00") # 40 bytes per section header
    #appendbytes("00 00") # no section headers


    # section header count
    appendbytes("06 00") # 6 section headers


    # index of names section
    appendbytes("05 00")
    #appendbytes("00 00")
    # and that's our header!


    

def program_header():
    print("writing program header...")
    # p_type
    appendbytes("01 00 00 00") # load this segment into memory
    # where to read
    appendbytes("00 00 00 00")
    # virtual address location to load to
    appendbytes("00 00 01 00") # 0x00010000
    # physical address location
    appendbytes("00 00 01 00") # same
    # size on file
    appendbytes("01 00 00 00") # 232 bytes
    #appendbytes("90 00 00 00") # 232 bytes
    # size in memory
    appendbytes("01 00 00 00") # 232 bytes
    #appendbytes("90 00 00 00") #
    # p_flags
    appendbytes("05 00 00 00") # readable and executable

def load_instructions():
    global elf
    print(f"bytes in header and prog header: {len(elf)}")
    print("writing program...")
    # I still gotta decode this bit
    appendbytes("0010 0000 0100 0000 e800 0000 e810 0100")
    appendbytes("e810 0100 0f00 0000 0f00 0000 0600 0000")
    appendbytes("0010 0000 0400 0000 9400 0000 9400 0100")
    appendbytes("9400 0100 2400 0000 2400 0000 0400 0000")
    appendbytes("0400 0000 0400 0000 1400 0000 0300 0000")
    appendbytes("474e 5500 df5e df2c aa04 c617 23b7 1c13")
    appendbytes("6a41 b508 feda 7146 0e20 a0e3 2010 9fe5")
    appendbytes("0470 a0e3 0930 a0e3 0100 a0e3 0000 00ef")
    appendbytes("0130 53e2 fbff ffca 0000 a0e3 0170 a0e3")
    appendbytes("0000 00ef e810 0100 4864 5e6c 6f2c 2077")
    appendbytes("6f64 6c64 210a 0041 1100 0000 6100 0000")
if __name__=="__main__":

    make_header()
    program_header()
    load_instructions()
    print(word_to_number(28))
    print(word_to_number(32))
    print(f"program offset: {hex(word_to_number(28))}")
    print(f"program header sizes: {hex(half_to_number(42))}")
    size = hex(len(elf))
    print(f"bytes: {size}")
    with open("./myelf","wb") as file:
        file.write(elf)

