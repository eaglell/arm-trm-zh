##### ​C6.2.34 B.cond

##### C6.2.34 B.cond

Branch conditionally

This instruction branches conditionally to a label at a PC-relative offset. This instruction provides a hint that this is not a subroutine call or return.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a33c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a33c" />

</div>

###### Encoding

<div>

    B.<cond>  <label>

</div>

###### Decode for this encoding

<div>

    let offset : bits(64) = SignExtend{64}(imm19::‘00’);
    let condition : bits(4) = cond;

</div>

###### Assembler Symbols

\<cond\>  
<a href="" id="isa_b_cond_cond_option">​</a>

Is one of the standard conditions, encoded in the standard way, and encoded in “cond”:

| **cond** | **\<cond\>** |
|----------|--------------|
| `0000`   | `EQ`         |
| `0001`   | `NE`         |
| `0010`   | `CS|HS`      |
| `0011`   | `CC|LO`      |
| `0100`   | `MI`         |
| `0101`   | `PL`         |
| `0110`   | `VS`         |
| `0111`   | `VC`         |
| `1000`   | `HI`         |
| `1001`   | `LS`         |
| `1010`   | `GE`         |
| `1011`   | `LT`         |
| `1100`   | `GT`         |
| `1101`   | `LE`         |
| `1110`   | `AL`         |
| `1111`   | `NV`         |

<!-- -->

\<label\>  
<a href="" id="isa_b_cond_imm19_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range +/-1MB, is encoded as “imm19” times 4.

###### Operation

<div>

    let branch_conditional : boolean = TRUE;
    if ConditionHolds(condition) then
        BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
    else
        BranchNotTaken(BranchType_DIR, branch_conditional);
    end;

</div>
