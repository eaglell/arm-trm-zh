##### ​F6.1.244 VSTM, VSTMDB, VSTMIA

##### F6.1.244 VSTM, VSTMDB, VSTMIA

Store multiple SIMD&FP registers stores multiple registers from the Advanced SIMD and floating-point register file to consecutive memory locations using an address from a general-purpose register.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-170-VPUSH?lang=en#isa_vpush_vstm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-170-VPUSH?lang=en#isa_vpush_vstm">VPUSH</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-244-VSTM--VSTMDB--VSTMIA?lang=en#isa_vstm_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa5e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa5e" />

</div>

###### Encoding for the Decrement Before variant

Applies when `(P == '1' && U == '0' && W == '1')`

<div>

    VSTMDB{<c>}{<q>}{.<size>}  <Rn>!, <dreglist>

</div>

###### Encoding for the Increment After variant

Applies when `(P == '0' && U == '1')`

<div>

    VSTM{<c>}{<q>}{.<size>}  <Rn>{!}, <dreglist> // (Preferred syntax)

</div>

<div>

    VSTMIA{<c>}{<q>}{.<size>}  <Rn>{!}, <dreglist>

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && U == ‘0’ && W == ‘0’ then See(“Related encodings”); end;
    if P == ‘1’ && W == ‘0’ then See(“VSTR”); end;
    if P == U && W == ‘1’ then Undefined(); end;
    // Remaining combinations are PUW = 010 (IA without !), 011 (IA with !), 101 (DB with !)
    let single_regs : boolean = FALSE;
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let regs : integer = UInt(imm8) DIVRM 2;  // If UInt(imm8) is odd, see “FSTDBMX, FSTMIAX”.
    if n == 15 && (wback || CurrentInstrSet() != InstrSet_A32) then UnpredictableProcedure(); end;
    if regs == 0 || regs > 16 || (d+regs) > 32 then UnpredictableProcedure(); end;
    if imm8[0] == ‘1’ && (d+regs) > 16 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `regs == 0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as a `VSTM` with the same addressing mode but stores no registers.

If `regs > 16 || (d+regs) > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a19b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a19b" />

</div>

###### Encoding for the Decrement Before variant

Applies when `(P == '1' && U == '0' && W == '1')`

<div>

    VSTMDB{<c>}{<q>}{.<size>}  <Rn>!, <sreglist>

</div>

###### Encoding for the Increment After variant

Applies when `(P == '0' && U == '1')`

<div>

    VSTM{<c>}{<q>}{.<size>}  <Rn>{!}, <sreglist> // (Preferred syntax)

</div>

<div>

    VSTMIA{<c>}{<q>}{.<size>}  <Rn>{!}, <sreglist>

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && U == ‘0’ && W == ‘0’ then See(“Related encodings”); end;
    if P == ‘1’ && W == ‘0’ then See(“VSTR”); end;
    if P == U && W == ‘1’ then Undefined(); end;
    // Remaining combinations are PUW = 010 (IA without !), 011 (IA with !), 101 (DB with !)
    let single_regs : boolean = TRUE;
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    let d : integer = UInt(Vd::D);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let regs : integer = UInt(imm8);
    if n == 15 && (wback || CurrentInstrSet() != InstrSet_A32) then UnpredictableProcedure(); end;
    if regs == 0 || (d+regs) > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `regs == 0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as a `VSTM` with the same addressing mode but stores no registers.

If `(d+regs) > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c7f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c7f" />

</div>

###### Encoding for the Decrement Before variant

Applies when `(P == '1' && U == '0' && W == '1')`

<div>

    VSTMDB{<c>}{<q>}{.<size>}  <Rn>!, <dreglist>

</div>

###### Encoding for the Increment After variant

Applies when `(P == '0' && U == '1')`

<div>

    VSTM{<c>}{<q>}{.<size>}  <Rn>{!}, <dreglist> // (Preferred syntax)

</div>

<div>

    VSTMIA{<c>}{<q>}{.<size>}  <Rn>{!}, <dreglist>

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && U == ‘0’ && W == ‘0’ then See(“Related encodings”); end;
    if P == ‘1’ && W == ‘0’ then See(“VSTR”); end;
    if P == U && W == ‘1’ then Undefined(); end;
    // Remaining combinations are PUW = 010 (IA without !), 011 (IA with !), 101 (DB with !)
    let single_regs : boolean = FALSE;
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let regs : integer = UInt(imm8) DIVRM 2;  // If UInt(imm8) is odd, see “FSTDBMX, FSTMIAX”.
    if n == 15 && (wback || CurrentInstrSet() != InstrSet_A32) then UnpredictableProcedure(); end;
    if regs == 0 || regs > 16 || (d+regs) > 32 then UnpredictableProcedure(); end;
    if imm8[0] == ‘1’ && (d+regs) > 16 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `regs == 0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as a `VSTM` with the same addressing mode but stores no registers.

If `regs > 16 || (d+regs) > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b29?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b29" />

</div>

###### Encoding for the Decrement Before variant

Applies when `(P == '1' && U == '0' && W == '1')`

<div>

    VSTMDB{<c>}{<q>}{.<size>}  <Rn>!, <sreglist>

</div>

###### Encoding for the Increment After variant

Applies when `(P == '0' && U == '1')`

<div>

    VSTM{<c>}{<q>}{.<size>}  <Rn>{!}, <sreglist> // (Preferred syntax)

</div>

<div>

    VSTMIA{<c>}{<q>}{.<size>}  <Rn>{!}, <sreglist>

</div>

###### Decode for all variants of this encoding

<div>

    if P == ‘0’ && U == ‘0’ && W == ‘0’ then See(“Related encodings”); end;
    if P == ‘1’ && W == ‘0’ then See(“VSTR”); end;
    if P == U && W == ‘1’ then Undefined(); end;
    // Remaining combinations are PUW = 010 (IA without !), 011 (IA with !), 101 (DB with !)
    let single_regs : boolean = TRUE;
    let add : boolean = (U == ‘1’);
    let wback : boolean = (W == ‘1’);
    let d : integer = UInt(Vd::D);
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8::‘00’);
    let regs : integer = UInt(imm8);
    if n == 15 && (wback || CurrentInstrSet() != InstrSet_A32) then UnpredictableProcedure(); end;
    if regs == 0 || (d+regs) > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `regs == 0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as a `VSTM` with the same addressing mode but stores no registers.

If `(d+regs) > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegjebfh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegjebfh">VSTM</a>.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-11-Advanced-SIMD-and-System-register-load-store-and-64-bit-move?lang=en#t32_encoding_index_simdfp_mov64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-11-Advanced-SIMD-and-System-register-load-store-and-64-bit-move?lang=en#t32_encoding_index_simdfp_mov64">Advanced SIMD and floating-point 64-bit move</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-15-Advanced-SIMD-and-System-register-load-store-and-64-bit-move?lang=en#a32_encoding_index_movsimdfpgp64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-15-Advanced-SIMD-and-System-register-load-store-and-64-bit-move?lang=en#a32_encoding_index_movsimdfpgp64">Advanced SIMD and floating-point 64-bit move</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vstm_c__5">​</a> <a href="" id="isa_vstm_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vstm_qw_option">​</a> <a href="" id="isa_vstm_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<size\>  
<a href="" id="isa_vstm_vstm_size">​</a>

An optional data size specifier. If present, it must be equal to the size in bits, 32 or 64, of the registers being transferred.

<!-- -->

\<Rn\>  
<a href="" id="isa_vstm_rn__29">​</a>

Is the general-purpose base register, encoded in the “Rn” field. If writeback is not specified, the PC can be used. However, Arm deprecates use of the PC.

<!-- -->

\<dreglist\>  
<a href="" id="isa_vstm_registers__11">​</a>

Is the list of consecutively numbered 64-bit SIMD&FP registers to be transferred. The first register in the list is encoded in “D:Vd”, and “imm8” is set to twice the number of registers in the list. The list must contain at least one register, and must not contain more than 16 registers.

<!-- -->

!  
<a href="" id="isa_vstm_bang_choice__3">​</a>

Specifies base register writeback, encoded in “W”:

| **W** | **!**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<sreglist\>  
<a href="" id="isa_vstm_registers__10">​</a>

Is the list of consecutively numbered 32-bit SIMD&FP registers to be transferred. The first register in the list is encoded in “Vd:D”, and “imm8” is set to the number of registers in the list. The list must contain at least one register.

###### Alias Conditions

| **Alias** | **Is preferred when**                              |
|-----------|----------------------------------------------------|
| `VPUSH`   | `P == '1' && U == '0' && W == '1' && Rn == '1101'` |

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        var address : bits(32) = if add then R(n) else R(n)-imm32;
        for r = 0 to regs-1 do
            if single_regs then
                MemA{32}(address) = S(d+r);
                address = address+4;
            else
                // Store as two word-aligned words in the correct order for current endianness.
                if BigEndian(AccessType_ASIMD) then
                    MemA{32}(address) =  D(d+r)[63:32];
                    MemA{32}(address+4) =  D(d+r)[31:0];
                else
                    MemA{32}(address) = D(d+r)[31:0];
                    MemA{32}(address+4) = D(d+r)[63:32];
                end;
                address = address+8;
            end;
        end;
        if wback then R(n) = if add then R(n)+imm32 else R(n)-imm32; end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
