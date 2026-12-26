##### ​F6.1.147 VMUL (integer and
polynomial)

##### F6.1.147 VMUL (integer and polynomial)

Vector Multiply (integer and polynomial)

Vector Multiply multiplies corresponding elements in two vectors.

For information about multiplying polynomials, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic">Polynomial arithmetic over {0, 1}</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-147-VMUL--integer-and-polynomial-?lang=en#isa_vmul_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-147-VMUL--integer-and-polynomial-?lang=en#isa_vmul_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-147-VMUL--integer-and-polynomial-?lang=en#isa_vmul_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-147-VMUL--integer-and-polynomial-?lang=en#isa_vmul_i_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a349?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a349" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMUL{<c>}{<q>}.<dt>  {<Dd>, }<Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMUL{<c>}{<q>}.<dt>  {<Qd>, }<Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ || (op == ‘1’ && size != ‘00’) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let unsigned : boolean = FALSE;  // “Don’t care” value: TRUE produces same functionality
    let polynomial : boolean = (op == ‘1’);
    let long_destination : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af8d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af8d" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMUL{<c>}{<q>}.<dt>  {<Dd>, }<Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMUL{<c>}{<q>}.<dt>  {<Qd>, }<Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ || (op == ‘1’ && size != ‘00’) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let unsigned : boolean = FALSE;  // “Don’t care” value: TRUE produces same functionality
    let polynomial : boolean = (op == ‘1’);
    let long_destination : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vmul_i_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vmul_i_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vmul_i_qw_option">​</a> <a href="" id="isa_vmul_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vmul_i_dt_option__16">​</a>

Is the data type for the elements of the operands, encoded in “op:size”:

| **op** | **size** | **\<dt\>** |
|--------|----------|------------|
| `0`    | `00`     | `I8`       |
| `0`    | `01`     | `I16`      |
| `0`    | `10`     | `I32`      |
| `1`    | `00`     | `P8`       |

<!-- -->

\<Dd\>  
<a href="" id="isa_vmul_i_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vmul_i_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vmul_i_m_vm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vmul_i_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vmul_i_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vmul_i_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        for r = 0 to regs-1 do
            for e = 0 to elements-1 do
                let op1elt : bits(esize) = GetElem{esize, 64}(Din(n+r), e);
                let op2elt : bits(esize) = GetElem{esize, 64}(Din(m+r), e);
                var product : bits(2 * esize);
                if polynomial then
                    product = PolynomialMult{esize, esize}(op1elt, op2elt);
                else
                    let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
                    let element2 : integer = if unsigned then UInt(op2elt) else SInt(op2elt);
                    product = (element1 * element2)[2*esize-1:0];
                end;
                if long_destination then
                    let dest : bits(128) = Q(d>>1);
                    Q(d>>1) = SetElem{128, 2*esize}(dest, e, product);
                else
                    let dest : bits(64) = D(d+r);
                    D(d+r) = SetElem{64, esize}(dest, e, product[esize-1:0]);
                end;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
