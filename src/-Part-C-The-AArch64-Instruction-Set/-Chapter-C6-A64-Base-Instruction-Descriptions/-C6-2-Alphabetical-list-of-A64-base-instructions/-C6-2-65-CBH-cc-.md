##### ​C6.2.65
CBH<cc>

##### C6.2.65 CBH\<cc\>

Compare halfwords and branch

This instruction compares the halfword values in two registers, and conditionally branches to a label at a PC-relative offset if the condition is true. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This instruction is used by the pseudo-instructions <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-66-CBHLE?lang=en#isa_cbhle_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-66-CBHLE?lang=en#isa_cbhle_regs">CBHLE</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-67-CBHLO?lang=en#isa_cbhlo_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-67-CBHLO?lang=en#isa_cbhlo_regs">CBHLO</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-68-CBHLS?lang=en#isa_cbhls_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-68-CBHLS?lang=en#isa_cbhls_regs">CBHLS</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-69-CBHLT?lang=en#isa_cbhlt_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-69-CBHLT?lang=en#isa_cbhlt_regs">CBHLT</a>.

###### Branch

###### (FEAT_CMPBR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c4c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c4c" />

</div>

###### Encoding for the Greater than variant

Applies when `(cc == '000')`

<div>

    CBHGT  <Wt>, <Wm>, <label>

</div>

###### Encoding for the Greater than or equal variant

Applies when `(cc == '001')`

<div>

    CBHGE  <Wt>, <Wm>, <label>

</div>

###### Encoding for the Higher variant

Applies when `(cc == '010')`

<div>

    CBHHI  <Wt>, <Wm>, <label>

</div>

###### Encoding for the Higher or same variant

Applies when `(cc == '011')`

<div>

    CBHHS  <Wt>, <Wm>, <label>

</div>

###### Encoding for the Equal variant

Applies when `(cc == '110')`

<div>

    CBHEQ  <Wt>, <Wm>, <label>

</div>

###### Encoding for the Not equal variant

Applies when `(cc == '111')`

<div>

    CBHNE  <Wt>, <Wm>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_CMPBR) then EndOfDecode(Decode_UNDEF); end;
    let datasize : integer{} = 8 << UInt(H);
    let t : integer = UInt(Rt);
    let m : integer = UInt(Rm);
    let offset : bits(64) = SignExtend{64}(imm9::‘00’);
    var op : CmpOp;
    var unsigned : boolean;
    case cc of
        when ‘000’ => op = Cmp_GT; unsigned = FALSE;
        when ‘001’ => op = Cmp_GE; unsigned = FALSE;
        when ‘010’ => op = Cmp_GT; unsigned = TRUE;
        when ‘011’ => op = Cmp_GE; unsigned = TRUE;
        when ‘110’ => op = Cmp_EQ; unsigned = TRUE;
        when ‘111’ => op = Cmp_NE; unsigned = TRUE;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_cbhcc_regs_wtorwzr">​</a>

Is the 32-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_cbhcc_regs_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<label\>  
<a href="" id="isa_cbhcc_regs_imm9_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as “imm9” times 4.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(t);
    let operand2 : bits(datasize) = X{datasize}(m);
    let branch_conditional : boolean = TRUE;
    let value1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
    let value2 : integer = if unsigned then UInt(operand2) else SInt(operand2);
    var cond : boolean;
    case op of
        when Cmp_EQ => cond = value1 == value2;
        when Cmp_NE => cond = value1 != value2;
        when Cmp_GE => cond = value1 >= value2;
        when Cmp_GT => cond = value1 >  value2;
    end;
    if cond then
        BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
    else
        BranchNotTaken(BranchType_DIR, branch_conditional);
    end;

</div>
