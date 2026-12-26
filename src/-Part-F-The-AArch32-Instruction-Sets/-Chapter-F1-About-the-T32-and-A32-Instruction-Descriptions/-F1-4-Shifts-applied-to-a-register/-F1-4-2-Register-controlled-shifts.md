##### ​F1.4.2
Register controlled shifts

##### F1.4.2 Register controlled shifts

These are available only in A32 instructions.

`<type>` is the type of shift to apply to the value read from `<Rm>`. It must be one of:

`ASR`  
Arithmetic shift right, encoded as type = `0b10`.

`LSL`  
Logical shift left, encoded as type = `0b00`.

`LSR`  
Logical shift right, encoded as type = `0b01`.

`ROR`  
Rotate right, encoded as type = `0b11`.

The bottom byte of `<Rs>` contains the shift amount.
