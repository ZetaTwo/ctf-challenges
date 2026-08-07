meta:
  id: snes9x_savestate
  endian: be
seq:
  - id: magic
    contents: "#!s9xsnp"
  - id: sep1
    contents: ":"
  - id: version
    type: u1
    repeat: expr
    repeat-expr: 4
  - id: sep2
    contents: "\n"
  - id: blocks
    repeat: eos
    type: block

types:
  block_len:
    seq:
      - id: digits
        type: u1
        repeat: expr
        repeat-expr: 6
    instances:
      value:
        value: (digits[0]-0x30)*100000 + (digits[1]-0x30)*10000 + (digits[2]-0x30)*1000 + (digits[3]-0x30)*100 + (digits[4]-0x30)*10 + (digits[5]-0x30)*1 


  block:
    seq:
      - id: type
        type: str
        size: 3
        encoding: ASCII
      - id: sep1
        contents: ":"
      - id: length
        type: block_len
      - id: sep2
        contents: ":"
      - id: data
        size: length.value
