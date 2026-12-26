##### ​C6.2.219 LDR
(literal)

##### C6.2.219 LDR (literal)

Load register (literal)

This instruction calculates an address from the PC value and an immediate offset, loads a word from memory, and writes it to a register. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a91c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a91c" />

</div>

###### Encoding for the 32-bit variant

Applies when `(opc == '00')`

<div>

    LDR  <Wt>, <label>

</div>

###### Encoding for the 64-bit variant

Applies when `(opc == '01')`

<div>

    LDR  <Xt>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    let t : integer{} = UInt(Rt);
    let size : integer{} = 4 << UInt(opc[0]);
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = FALSE;
    let offset : bits(64) = SignExtend{64}(imm19::‘00’);

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_ldr_lit_gen_wtorwzr__2">​</a>

Is the 32-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<label\>  
<a href="" id="isa_ldr_lit_gen_imm19_offset__2">​</a>

Is the program label from which the data is to be loaded. Its offset from the address of this instruction, in the range +/-1MB, is encoded as “imm19” times 4.

<!-- -->

\<Xt\>  
<a href="" id="isa_ldr_lit_gen_xtorxzr__8">​</a>

Is the 64-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

###### Operation

<div>

    let address : bits(64) = PC64() + offset;
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                      tagchecked, t);
    X{size * 8}(t) = Mem{size * 8}(address, accdesc);

</div>
