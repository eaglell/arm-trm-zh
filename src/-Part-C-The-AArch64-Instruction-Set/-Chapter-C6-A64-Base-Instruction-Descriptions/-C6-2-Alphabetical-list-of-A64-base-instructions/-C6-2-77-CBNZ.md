##### ​C6.2.77 CBNZ

##### C6.2.77 CBNZ

Compare and branch on nonzero

This instruction compares the value in a register with zero, and conditionally branches to a label at a PC-relative offset if the comparison is not equal. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2ae?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2ae" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CBNZ  <Wt>, <label>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CBNZ  <Xt>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    let t : integer = UInt(Rt);
    let datasize : integer{} = 32 << UInt(sf);
    let offset : bits(64) = SignExtend{64}(imm19::‘00’);

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_cbnz_wtorwzr">​</a>

Is the 32-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<label\>  
<a href="" id="isa_cbnz_imm19_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range +/-1MB, is encoded as “imm19” times 4.

<!-- -->

\<Xt\>  
<a href="" id="isa_cbnz_xtorxzr">​</a>

Is the 64-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

###### Operation

<div>

    let branch_conditional : boolean = TRUE;
    let operand1 : bits(datasize) = X{datasize}(t);
    if !IsZero(operand1) then
        BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
    else
        BranchNotTaken(BranchType_DIR, branch_conditional);
    end;

</div>
