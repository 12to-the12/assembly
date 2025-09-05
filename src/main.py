#!/usr/bin/python3
"""
we can do away with section headers entirely for executables
"""
print("STARTING ELF MAKER")

# can't just be bytes anymore, needs to be mutable
elf = bytearray([])

# because we can't address the lowest memory, even in virtual memory space
address_space_offset = 0x10000



# tag and it's location
codepoints = {}
# tag to read and where to put it's value
injection_points = {}

# true means memory space, false means program space
injection_types = {}

# records a location associated with a tag
def make_codepoint(tag):
    global codepoints, elf
    codepoints[tag] = whereami()
    print(f"found codepoint {tag}: {hex(codepoints[tag])}")

# records a place to insert a tag
# assumes word!
def inject_codepoint(tag,memory_space=False):
    global injection_points, injection_types
    # has to be keyed with address because otherwise tags aren't unique
    location = whereami()
    
    injection_types[location]=memory_space
    
    injection_points[location] = tag
    # pads one word for future injection
    #padding(4)
    print(f"injectionpoint for {tag} at {hex(whereami())}, memory addr: {memory_space}")
    #padding = word_to_number(generate_padding(4))
    padding(4)


def substitute_codepoints():
    global elf
    for place_to_modify in injection_points:
        tag = injection_points[place_to_modify]
        value_to_inject = codepoints[tag]

        # convert from filespace to memoryspace if so needed
        should_address_memory_space = injection_types[place_to_modify]
        if should_address_memory_space:
            value_to_inject += address_space_offset

        print(f"injecting word {tag}={hex(value_to_inject)} at {hex(place_to_modify)}")
        value_to_inject = hex_to_little_endian_word(value_to_inject)
        print(value_to_inject)
        # expects a bytearray
        overwrite_bytes(value_to_inject, place_to_modify)

        




def hex_to_little_endian_word(hex_num):
    if type(hex_num)==bytearray: hex_num = word_to_number(hex_num)
    assert type(hex_num) == int, f"hex_num is a {type(hex_num)}"
    byte_1 = hex_num%(1<<8) # our number modded over 256
    byte_2 = (hex_num>>8)%(1<<8) # our number modded over space in 2 bytes
    byte_3 = (hex_num>>16)%(1<<8)
    byte_4 = (hex_num>>24)%(1<<8)
    byte_string =  f"{byte_1:02x} {byte_2:02x} {byte_3:02x} {byte_4:02x}"
    arr = bytearray.fromhex(byte_string)
    return arr

def word(hex_num):
    assert type(hex_num) == int, f"hex_num is a {type(hex_num)}"
    append_bytearray(hex_to_little_endian_word(hex_num))

def hex_to_little_endian_half_word(hex_num):
    if type(hex_num)==bytearray: hex_num = half_to_number(hex_num)
    assert type(hex_num) == int, f"hex_num is a {type(hex_num)}"
    byte_1 = hex_num%(1<<(8*1))
    byte_2 = (hex_num>>8)%(1<<(8*2))
    byte_string = f"{byte_1:02x} {byte_2:02x}"
    arr = bytearray.fromhex(byte_string)
    return arr

def half_word(hex_num):
    assert type(hex_num) == int, f"hex_num is a {type(hex_num)}"
    append_bytearray(hex_to_little_endian_half_word(hex_num))

def word_to_number(arr):
    global elf
    assert type(arr) == bytearray, f"arr is a {type(arr)}"
    return (arr[0])+(arr[1]<<8)+(arr[2]<<16)+(arr[3]<<24)

def half_to_number(arr):
    global elf
    assert type(arr) == bytearray, f"arr is a {type(arr)}"
    return (arr[0])+(arr[1]<<8)

def addbytes(hex_string):
    global elf
    assert type(hex_string) == str, f"hex_string is a {type(hex_string)}"
    
    arr = bytearray.fromhex(hex_string)
    elf += arr

def append_bytearray(arr):
    global elf
    #assert type(arr) == bytearray, f"arr is a {type(arr)}"
    elf += arr



def overwrite_bytes(arr, index):
    global elf
    assert type(arr) == bytearray, f"arr is a {type(arr)}"
    byte_count = len(arr)
    elf[index:index+byte_count] = arr

def generate_padding(byte_count):
    byte_string = (byte_count//4)*"DEADBEEF"
    if byte_count%4!=0:
        byte_string += (byte_count%4)*"DD"
    return bytearray.fromhex(byte_string)

def padding(byte_count):
    global elf
    elf += generate_padding(byte_count)

def whereami(tag=""):
    global elf
    location = len(elf)
    if tag:
        print(f"{tag}:  ",end="") 
    print(f"{hex(location)}")
    return location







def elf_header(exec_start_position=0x100b8):
    print("writing elf header...")
    
    # magic number
    addbytes("7F 45 4C 46")
    
    # 32 bits, little endian
    addbytes("01 01")
    
    # version
    word(0x1)
    
    # padding
    #padding(0x6)

    make_codepoint(".stenography")
    addbytes("41 42 43 44 45 46")
    # this is an executable
    half_word(0x2)

    # this is an arm processor
    half_word(0x28)
    
    # e_version
    word(0x1)
    
    # execution start position
    inject_codepoint(exec_start_position,memory_space=True)
    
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
    inject_codepoint(location_in_file)

    # virtual address location to load to
    inject_codepoint(location_in_file,memory_space=True)

    # physical address location
    inject_codepoint(location_in_file,memory_space=True)

    # size on file
    word(size)
    # size in memory
    word(size)
    # p_flags
    word(0x5) # readable and executable bit flags

    # weird alignment thing
    word(0x1)

def svc(out=0):
    out = out.to_bytes(3,byteorder='little')
    out += bytearray.fromhex("ef")
    append_bytearray(out)

# takes register number and integer
def mov(rn, rd):
    global elf
    assert type(rd)==int
    print("mov macro")
    assert rn<(1<<4)
    assert rd<(1<<8)

    tmp = b""
    tmp += (rd).to_bytes(1,byteorder='big')
    tmp += (rn<<4).to_bytes(1,byteorder='big')
    tmp += bytearray.fromhex("a0 e3")
    print(f"{tmp=}")

    append_bytearray(tmp)
    
# assumes a relative offset
# the pc counter is 2 words ahead of the current instruction at any given time!
def ldr(rn, words_offset):
    tmp = b""
    tmp += ( (words_offset-0x2)*0x4).to_bytes(1,byteorder='big')
    tmp += (rn<<4).to_bytes(1,byteorder='big')
    tmp += bytearray.fromhex("9f e5")
    print(f"ldr macro: {tmp=}")

    append_bytearray(tmp)
    
    
def nop():
    addbytes("00 f0 20 e3 ")

# destination is words to jump
def branch(conditionals, destination):
    # 31 20 29 28 | 27 26 25 24 | 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1
    #    cond        1  0  1  0             imm24
    immediate = (destination-0x2).to_bytes(3,byteorder='big',signed=True)

    branch = 0xa
    
    tmp = b""
    tmp += immediate
    tmp += ((conditionals<<4) | branch).to_bytes(1,byteorder='big')
    append_bytearray(tmp)

def machine_code():
    global elf
    # former program header padding

    padding(64)
    make_codepoint(".text")

    # for byte: if smaller than 10 print with digit offset, otherwise print with letter offset
    
    nop()
    nop()
    nop()
    nop()
    nop()
    mov(2,0x11)
    whereami("<ldr> ")
    ldr(1,12+16)
    mov(7,4)
    mov(3,9)



    mov(0, 1)
    nop()
    nop()
    svc()
    addbytes("0130 53e2 ") # subs r3, r3, #1
    branch(0xc,-0x5)
    # ca ff ff fb
    # 0xc: cond 0xa: branch fffffb: immediate for -4
    mov(0,0)
    mov(7,1)
    svc()



    padding(64)

    # 0x30
    inject_codepoint(".data",memory_space=True)
    padding(64)



    make_codepoint(".data")
    # Hello, W
    addbytes("4865 6c6c 6f2c 2077")
    # orld!\n
    addbytes("6f72 6c64 210a DEAD")




if __name__=="__main__":
    make_codepoint(".start")
    elf_header(exec_start_position=".text")
    #elf_header(exec_start_position=0x10074)
    program_header(location_in_file=".start")
    #program_header(location_in_file=0x0,addr=0x10000)
    program_header(location_in_file=".data")
    #program_header(location_in_file=0xa8,addr=0x0100a8)

    # former program header padding
    machine_code()


    substitute_codepoints()



    with open("./myelf","wb") as file:
        file.write(elf)
