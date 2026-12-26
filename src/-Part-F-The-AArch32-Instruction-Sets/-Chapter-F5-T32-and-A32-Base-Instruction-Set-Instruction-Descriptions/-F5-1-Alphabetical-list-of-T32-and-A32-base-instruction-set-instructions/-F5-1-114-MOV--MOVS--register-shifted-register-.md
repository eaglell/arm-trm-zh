##### ​F5.1.114 MOV, MOVS (register-shifted
register)

##### F5.1.114 MOV, MOVS (register-shifted register)

Move (register-shifted register) copies a register-shifted register value to the destination register. It can optionally update the condition flags based on the value.

This instruction is used by the aliases <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-17-ASRS--register-?lang=en#isa_asrs_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-17-ASRS--register-?lang=en#isa_asrs_mov_rr">ASRS (register)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-15-ASR--register-?lang=en#isa_asr_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-15-ASR--register-?lang=en#isa_asr_mov_rr">ASR (register)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-103-LSLS--register-?lang=en#isa_lsls_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-103-LSLS--register-?lang=en#isa_lsls_mov_rr">LSLS (register)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-101-LSL--register-?lang=en#isa_lsl_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-101-LSL--register-?lang=en#isa_lsl_mov_rr">LSL (register)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-107-LSRS--register-?lang=en#isa_lsrs_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-107-LSRS--register-?lang=en#isa_lsrs_mov_rr">LSRS (register)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-105-LSR--register-?lang=en#isa_lsr_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-105-LSR--register-?lang=en#isa_lsr_mov_rr">LSR (register)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr">RORS (register)</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-162-ROR--register-?lang=en#isa_ror_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-162-ROR--register-?lang=en#isa_ror_mov_rr">ROR (register)</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b18f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b18f" />

</div>

###### Encoding for the Flag setting variant

Applies when `(S == '1')`

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm>, <shift> <Rs>

</div>

###### Encoding for the Not flag setting variant

Applies when `(S == '0')`

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm>, <shift> <Rs>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let m : integer = UInt(Rm);
    let s : integer = UInt(Rs);
    let setflags : boolean = (S == ‘1’);
    let shift_t : SRType = DecodeRegShift(stype);
    if d == 15 || m == 15 || s == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b03?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b03" />

</div>

###### Encoding for the Arithmetic shift right variant

Applies when `(op == '0100')`

<div>

    MOV<c>{<q>}  <Rdm>, <Rdm>, ASR <Rs> // (InITBlock())

</div>

<div>

    MOVS{<q>}  <Rdm>, <Rdm>, ASR <Rs> // (Outside IT block)

</div>

###### Encoding for the Logical shift left variant

Applies when `(op == '0010')`

<div>

    MOV<c>{<q>}  <Rdm>, <Rdm>, LSL <Rs> // (InITBlock())

</div>

<div>

    MOVS{<q>}  <Rdm>, <Rdm>, LSL <Rs> // (Outside IT block)

</div>

###### Encoding for the Logical shift right variant

Applies when `(op == '0011')`

<div>

    MOV<c>{<q>}  <Rdm>, <Rdm>, LSR <Rs> // (InITBlock())

</div>

<div>

    MOVS{<q>}  <Rdm>, <Rdm>, LSR <Rs> // (Outside IT block)

</div>

###### Encoding for the Rotate right variant

Applies when `(op == '0111')`

<div>

    MOV<c>{<q>}  <Rdm>, <Rdm>, ROR <Rs> // (InITBlock())

</div>

<div>

    MOVS{<q>}  <Rdm>, <Rdm>, ROR <Rs> // (Outside IT block)

</div>

###### Decode for all variants of this encoding

<div>

    if ! op IN {‘0010’, ‘0011’, ‘0100’, ‘0111’} then See(“Related encodings”); end;
    let d : integer = UInt(Rdm);
    let m : integer = UInt(Rdm);
    let s : integer = UInt(Rs);
    let setflags : boolean = !InITBlock();
    let shift_t : SRType = DecodeRegShift(op[2]::op[0]);

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adb7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adb7" />

</div>

###### Encoding for the Flag setting variant

Applies when `(S == '1')`

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm>, <shift> <Rs>

</div>

<div>

    MOVS.W  <Rd>, <Rm>, <shift> <Rs> // (Outside IT block, and <Rd>, <Rm>, <shift>, <Rs> can be represented in T1)

</div>

###### Encoding for the Not flag setting variant

Applies when `(S == '0')`

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm>, <shift> <Rs>

</div>

<div>

    MOV<c>.W  <Rd>, <Rm>, <shift> <Rs> // (Inside IT block, and <Rd>, <Rm>, <shift>, <Rs> can be represented in T1)

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let m : integer = UInt(Rm);
    let s : integer = UInt(Rs);
    let setflags : boolean = (S == ‘1’);
    let shift_t : SRType = DecodeRegShift(stype);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || m == 15 || s == 15 then UnpredictableProcedure(); end;

</div>

Related encodings: In encoding T1, for an `op` field value that is not described above, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-1-16-bit?lang=en#t32_encoding_index_dpint16_2l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-1-16-bit?lang=en#t32_encoding_index_dpint16_2l">Data-processing (two low registers)</a>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_mov_rr_c__5">​</a> <a href="" id="isa_mov_rr_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_mov_rr_qw_option">​</a> <a href="" id="isa_mov_rr_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_mov_rr_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_mov_rr_rm__2">​</a>

Is the general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_mov_rr_shift_option__5">​</a>

Is the type of shift to be applied to the second source register, encoded in “stype”:

| **stype** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `ROR`         |

<!-- -->

\<Rs\>  
<a href="" id="isa_mov_rr_rs__2">​</a>

Is the general-purpose source register holding a shift amount in its bottom 8 bits, encoded in the “Rs” field.

<!-- -->

\<Rdm\>  
<a href="" id="isa_mov_rr_rdm">​</a>

Is the general-purpose source register and the destination register, encoded in the “Rdm” field.

###### Alias Conditions

| **Alias**         | **Of variant**              | **Is preferred when**          |
|-------------------|-----------------------------|--------------------------------|
| `ASRS (register)` | `A1 Flag setting`           | `S == '1' && stype == '10'`    |
| `ASRS (register)` | `T1 Arithmetic shift right` | `op == '0100' && !InITBlock()` |
| `ASRS (register)` | `T2 Flag setting`           | `stype == '10' && S == '1'`    |
| `ASRS (register)` | `T2 Flag setting`           | `Unconditionally`              |
| `ASR (register)`  | `A1 Not flag setting`       | `S == '0' && stype == '10'`    |
| `ASR (register)`  | `T1 Arithmetic shift right` | `op == '0100' && InITBlock()`  |
| `ASR (register)`  | `T2 Not flag setting`       | `stype == '10' && S == '0'`    |
| `ASR (register)`  | `T2 Not flag setting`       | `Unconditionally`              |
| `LSLS (register)` | `A1 Flag setting`           | `S == '1' && stype == '00'`    |
| `LSLS (register)` | `T1 Logical shift left`     | `op == '0010' && !InITBlock()` |
| `LSLS (register)` | `T2 Flag setting`           | `stype == '00' && S == '1'`    |
| `LSLS (register)` | `T2 Flag setting`           | `Unconditionally`              |
| `LSL (register)`  | `A1 Not flag setting`       | `S == '0' && stype == '00'`    |
| `LSL (register)`  | `T1 Logical shift left`     | `op == '0010' && InITBlock()`  |
| `LSL (register)`  | `T2 Not flag setting`       | `stype == '00' && S == '0'`    |
| `LSL (register)`  | `T2 Not flag setting`       | `Unconditionally`              |
| `LSRS (register)` | `A1 Flag setting`           | `S == '1' && stype == '01'`    |
| `LSRS (register)` | `T1 Logical shift right`    | `op == '0011' && !InITBlock()` |
| `LSRS (register)` | `T2 Flag setting`           | `stype == '01' && S == '1'`    |
| `LSRS (register)` | `T2 Flag setting`           | `Unconditionally`              |
| `LSR (register)`  | `A1 Not flag setting`       | `S == '0' && stype == '01'`    |
| `LSR (register)`  | `T1 Logical shift right`    | `op == '0011' && InITBlock()`  |
| `LSR (register)`  | `T2 Not flag setting`       | `stype == '01' && S == '0'`    |
| `LSR (register)`  | `T2 Not flag setting`       | `Unconditionally`              |
| `RORS (register)` | `A1 Flag setting`           | `S == '1' && stype == '11'`    |
| `RORS (register)` | `T1 Rotate right`           | `op == '0111' && !InITBlock()` |
| `RORS (register)` | `T2 Flag setting`           | `stype == '11' && S == '1'`    |
| `RORS (register)` | `T2 Flag setting`           | `Unconditionally`              |
| `ROR (register)`  | `A1 Not flag setting`       | `S == '0' && stype == '11'`    |
| `ROR (register)`  | `T1 Rotate right`           | `op == '0111' && InITBlock()`  |
| `ROR (register)`  | `T2 Not flag setting`       | `stype == '11' && S == '0'`    |
| `ROR (register)`  | `T2 Not flag setting`       | `Unconditionally`              |

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let shift_n : integer = UInt(R(s)[7:0]);
        let (result, carry) : (bits(32), bit) = Shift_C{32}(R(m), shift_t, shift_n, PSTATE.C);
        R(d) = result;
        if setflags then
            PSTATE.N = result[31];
            PSTATE.Z = IsZeroBit{32}(result);
            PSTATE.C = carry;
            // PSTATE.V unchanged
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
