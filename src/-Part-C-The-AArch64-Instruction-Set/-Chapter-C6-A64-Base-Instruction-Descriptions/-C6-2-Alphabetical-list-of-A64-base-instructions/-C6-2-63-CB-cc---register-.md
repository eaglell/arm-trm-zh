##### ​C6.2.63
CB<cc> (register)

##### C6.2.63 CB\<cc\> (register)

Compare registers and branch

This instruction compares the values in two registers, and conditionally branches to a label at a PC-relative offset if the condition is true. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This instruction is used by the pseudo-instructions <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-72-CBLE--register-?lang=en#isa_cble_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-72-CBLE--register-?lang=en#isa_cble_regs">CBLE (register)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-73-CBLO--register-?lang=en#isa_cblo_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-73-CBLO--register-?lang=en#isa_cblo_regs">CBLO (register)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-75-CBLS--register-?lang=en#isa_cbls_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-75-CBLS--register-?lang=en#isa_cbls_regs">CBLS (register)</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-76-CBLT--register-?lang=en#isa_cblt_regs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-76-CBLT--register-?lang=en#isa_cblt_regs">CBLT (register)</a>.

###### Branch

###### (FEAT_CMPBR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa3e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa3e" />

</div>

###### Encoding for the 32-bit greater than variant

Applies when `(sf == '0' && cc == '000')`

<div>

    CBGT  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 32-bit greater than or equal variant

Applies when `(sf == '0' && cc == '001')`

<div>

    CBGE  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 32-bit higher variant

Applies when `(sf == '0' && cc == '010')`

<div>

    CBHI  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 32-bit higher or same variant

Applies when `(sf == '0' && cc == '011')`

<div>

    CBHS  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 32-bit equal variant

Applies when `(sf == '0' && cc == '110')`

<div>

    CBEQ  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 32-bit not equal variant

Applies when `(sf == '0' && cc == '111')`

<div>

    CBNE  <Wt>, <Wm>, <label>

</div>

###### Encoding for the 64-bit greater than variant

Applies when `(sf == '1' && cc == '000')`

<div>

    CBGT  <Xt>, <Xm>, <label>

</div>

###### Encoding for the 64-bit greater than or equal variant

Applies when `(sf == '1' && cc == '001')`

<div>

    CBGE  <Xt>, <Xm>, <label>

</div>

###### Encoding for the 64-bit higher variant

Applies when `(sf == '1' && cc == '010')`

<div>

    CBHI  <Xt>, <Xm>, <label>

</div>

###### Encoding for the 64-bit higher or same variant

Applies when `(sf == '1' && cc == '011')`

<div>

    CBHS  <Xt>, <Xm>, <label>

</div>

###### Encoding for the 64-bit equal variant

Applies when `(sf == '1' && cc == '110')`

<div>

    CBEQ  <Xt>, <Xm>, <label>

</div>

###### Encoding for the 64-bit not equal variant

Applies when `(sf == '1' && cc == '111')`

<div>

    CBNE  <Xt>, <Xm>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_CMPBR) then EndOfDecode(Decode_UNDEF); end;
    let datasize : integer{} = 32 << UInt(sf);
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
<a href="" id="isa_cbcc_regs_wtorwzr">​</a>

Is the 32-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_cbcc_regs_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<label\>  
<a href="" id="isa_cbcc_regs_imm9_offset">​</a>

Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as “imm9” times 4.

<!-- -->

\<Xt\>  
<a href="" id="isa_cbcc_regs_xtorxzr">​</a>

Is the 64-bit name of the general-purpose register to be tested, encoded in the “Rt” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_cbcc_regs_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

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
