##### ​F6.1.114 VLDR (literal)

##### F6.1.114 VLDR (literal)

Load SIMD&FP register (literal) loads a single register from the Advanced SIMD and floating-point register file, using an address from the PC value and an immediate offset.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-114-VLDR--literal-?lang=en#isa_vldr_l_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab36?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab36" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VLDR{<c>}{<q>}.16  <Sd>, <label> // (Preferred syntax)

</div>

<div>

    VLDR{<c>}{<q>}.16  <Sd>, [PC, #{+/-}<imm>]

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VLDR{<c>}{<q>}{.32}  <Sd>, <label> // (Preferred syntax)

</div>

<div>

    VLDR{<c>}{<q>}{.32}  <Sd>, [PC, #{+/-}<imm>]

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VLDR{<c>}{<q>}{.64}  <Dd>, <label> // (Preferred syntax)

</div>

<div>

    VLDR{<c>}{<q>}{.64}  <Dd>, [PC, #{+/-}<imm>]

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let add : boolean = (U == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let imm32 : integer = UInt(imm8) << (if size == ‘01’ then 1 else 2);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = UInt(Rn);

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && cond != '1110'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ca3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ca3" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VLDR{<c>}{<q>}.16  <Sd>, <label> // (Preferred syntax)

</div>

<div>

    VLDR{<c>}{<q>}.16  <Sd>, [PC, #{+/-}<imm>]

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VLDR{<c>}{<q>}{.32}  <Sd>, <label> // (Preferred syntax)

</div>

<div>

    VLDR{<c>}{<q>}{.32}  <Sd>, [PC, #{+/-}<imm>]

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VLDR{<c>}{<q>}{.64}  <Dd>, <label> // (Preferred syntax)

</div>

<div>

    VLDR{<c>}{<q>}{.64}  <Dd>, [PC, #{+/-}<imm>]

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && InITBlock()  then UnpredictableProcedure(); end;
    let add : boolean = (U == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let imm32 : integer = UInt(imm8) << (if size == ‘01’ then 1 else 2);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = UInt(Rn);

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vldr_l_c__5">​</a> <a href="" id="isa_vldr_l_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vldr_l_qw_option">​</a> <a href="" id="isa_vldr_l_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Sd\>  
<a href="" id="isa_vldr_l_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<label\>  
<a href="" id="isa_vldr_l_label__12">​</a>

The label of the literal data item to be loaded.

For the single-precision scalar or double-precision scalar variants: the assembler calculates the required value of the offset from the Align(PC, 4) value of the instruction to this label. Permitted values are multiples of 4 in the range -1020 to 1020.

For the half-precision scalar variant: the assembler calculates the required value of the offset from the Align(PC, 4) value of the instruction to this label. Permitted values are multiples of 2 in the range -510 to 510.

If the offset is zero or positive, `imm32` is equal to the offset and `add` == `TRUE`.

If the offset is negative, `imm32` is equal to minus the offset and `add` == `FALSE`.

<!-- -->

+/-  
<a href="" id="isa_vldr_l_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_vldr_l_imm__96">​</a>

For the “A1 Half-precision scalar” and “T1 Half-precision scalar” variants: is the optional unsigned immediate byte offset, a multiple of 2, in the range 0 to 510, defaulting to 0, and encoded in the “imm8” field as \<imm\>/2.

<a href="" id="isa_vldr_l_imm__97">​</a>

For the “A1 Double-precision scalar”, “A1 Single-precision scalar”, “T1 Double-precision scalar”, and “T1 Single-precision scalar” variants: is the optional unsigned immediate byte offset, a multiple of 4, in the range 0 to 1020, defaulting to 0, and encoded in the “imm8” field as \<imm\>/4.

<!-- -->

.32  
<a href="" id="isa_vldr_l_s_32">​</a>

Is an optional data size specifier for 32-bit memory accesses that can be used in the assembler source code, but is otherwise ignored.

<!-- -->

.64  
<a href="" id="isa_vldr_l_s_64">​</a>

Is an optional data size specifier for 64-bit memory accesses that can be used in the assembler source code, but is otherwise ignored.

<!-- -->

\<Dd\>  
<a href="" id="isa_vldr_l_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

The alternative syntax permits the addition or subtraction of the offset and the immediate offset to be specified separately, including permitting a subtraction of 0 that cannot be specified using the normal syntax. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-2-Unified-Assembler-Language/-F2-2-2-Use-of-labels-in-UAL-instruction-syntax?lang=en#babgciba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-2-Unified-Assembler-Language/-F2-2-2-Use-of-labels-in-UAL-instruction-syntax?lang=en#babgciba">Use of labels in UAL instruction syntax</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        let base : bits(32) = if n == 15 then AlignDownSize(PC32(),4) else R(n);
        let address : bits(32) = if add then (base + imm32) else (base - imm32);
        case esize of
            when 16 =>
                H(d) = MemA{16}(address);
            when 32 =>
                S(d) = MemA{32}(address);
            when 64 =>
                let word1 : bits(32) = MemA{32}(address);
                let word2 : bits(32) = MemA{32}(address+4);
                // Combine the word-aligned words in the correct order for current endianness.
                D(d) = if BigEndian(AccessType_ASIMD) then word1::word2 else word2::word1;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
