##### ​C6.2.231 LDRSW
(literal)

##### C6.2.231 LDRSW (literal)

Load register signed word (literal)

This instruction calculates an address from the PC value and an immediate offset, loads a word from memory, and writes it to a register. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a62c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a62c" />

</div>

###### Encoding

<div>

    LDRSW  <Xt>, <label>

</div>

###### Decode for this encoding

<div>

    let t : integer{} = UInt(Rt);
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = FALSE;
    let offset : bits(64) = SignExtend{64}(imm19::‘00’);

</div>

###### Assembler Symbols

\<Xt\>  
<a href="" id="isa_ldrsw_lit_xtorxzr__8">​</a>

Is the 64-bit name of the general-purpose register to be loaded, encoded in the “Rt” field.

<!-- -->

\<label\>  
<a href="" id="isa_ldrsw_lit_imm19_offset__2">​</a>

Is the program label from which the data is to be loaded. Its offset from the address of this instruction, in the range +/-1MB, is encoded as “imm19” times 4.

###### Operation

<div>

    let address : bits(64) = PC64() + offset;
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                      tagchecked, t);
    let data : bits(32) = Mem{32}(address, accdesc);
    X{64}(t) = SignExtend{64}(data);

</div>
