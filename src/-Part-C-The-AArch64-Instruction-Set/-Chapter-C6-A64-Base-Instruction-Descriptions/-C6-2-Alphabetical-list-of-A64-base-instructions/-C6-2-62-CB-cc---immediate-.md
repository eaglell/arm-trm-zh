##### ​C6.2.62
CB<cc> (immediate)

##### C6.2.62 CB\<cc\> (immediate)

Compare register with immediate and branch

This instruction compares the value in a register with an immediate, and conditionally branches to a label at a PC-relative offset if the comparison is true. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This instruction is used by the pseudo-instructions <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-64-CBGE--immediate-?lang=en#isa_cbge_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-64-CBGE--immediate-?lang=en#isa_cbge_imm">CBGE (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-70-CBHS--immediate-?lang=en#isa_cbhs_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-70-CBHS--immediate-?lang=en#isa_cbhs_imm">CBHS (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-71-CBLE--immediate-?lang=en#isa_cble_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-71-CBLE--immediate-?lang=en#isa_cble_imm">CBLE (immediate)</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-74-CBLS--immediate-?lang=en#isa_cbls_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-74-CBLS--immediate-?lang=en#isa_cbls_imm">CBLS (immediate)</a>.

###### Branch

###### (FEAT_CMPBR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a738?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a738" />

</div>

###### Encoding for the 32-bit greater than variant

Applies when `(sf == '0' && cc == '000')`

<div>

    CBGT  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 32-bit less than variant

Applies when `(sf == '0' && cc == '001')`

<div>

    CBLT  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 32-bit higher variant

Applies when `(sf == '0' && cc == '010')`

<div>

    CBHI  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 32-bit lower variant

Applies when `(sf == '0' && cc == '011')`

<div>

    CBLO  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 32-bit equal variant

Applies when `(sf == '0' && cc == '110')`

<div>

    CBEQ  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 32-bit not equal variant

Applies when `(sf == '0' && cc == '111')`

<div>

    CBNE  <Wt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit greater than variant

Applies when `(sf == '1' && cc == '000')`

<div>

    CBGT  <Xt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit less than variant

Applies when `(sf == '1' && cc == '001')`

<div>

    CBLT  <Xt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit higher variant

Applies when `(sf == '1' && cc == '010')`

<div>

    CBHI  <Xt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit lower variant

Applies when `(sf == '1' && cc == '011')`

<div>

    CBLO  <Xt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit equal variant

Applies when `(sf == '1' && cc == '110')`

<div>

    CBEQ  <Xt>, #<imm>, <label>

</div>

###### Encoding for the 64-bit not equal variant

Applies when `(sf == '1' && cc == '111')`

<div>

    CBNE  <Xt>, #<imm>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_CMPBR) then EndOfDecode(Decode_UNDEF); end;
    let datasize : integer{} = 32 << UInt(sf);
    let t : integer = UInt(Rt);
    let offset : bits(64) = SignExtend{64}(imm9::‘00’);
    var op : CmpOp;
    var unsigned : boolean;
    case cc of
        when ‘000’ => op = Cmp_GT; unsigned = FALSE;
        when ‘001’ => op = Cmp_LT; unsigned = FALSE;
        when ‘010’ => op = Cmp_GT; unsigned = TRUE;
        when ‘011’ => op = Cmp_LT; unsigned = TRUE;
        when ‘110’ => op = Cmp_EQ; unsigned = TRUE;
        when ‘111’ => op = Cmp_NE; unsigned = TRUE;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;
    let value2 : integer = UInt(imm6);

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_cbcc_imm_wtorwzr">​</a>

Is the 32-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<imm\>  
<a href="" id="isa_cbcc_imm_imm_cbr">​</a>

Is an unsigned immediate, in the range 0 to 63, encoded in the “imm6” field.

<!-- -->

\<label\>  
<a href="" id="isa_cbcc_imm_imm9_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as “imm9” times 4.

<!-- -->

\<Xt\>  
<a href="" id="isa_cbcc_imm_xtorxzr">​</a>

Is the 64-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(t);
    let branch_conditional : boolean = TRUE;
    let value1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
    var cond : boolean;
    case op of
        when Cmp_EQ => cond = value1 == value2;
        when Cmp_NE => cond = value1 != value2;
        when Cmp_LT => cond = value1 <  value2;
        when Cmp_GT => cond = value1 >  value2;
    end;
    if cond then
        BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
    else
        BranchNotTaken(BranchType_DIR, branch_conditional);
    end;

</div>
