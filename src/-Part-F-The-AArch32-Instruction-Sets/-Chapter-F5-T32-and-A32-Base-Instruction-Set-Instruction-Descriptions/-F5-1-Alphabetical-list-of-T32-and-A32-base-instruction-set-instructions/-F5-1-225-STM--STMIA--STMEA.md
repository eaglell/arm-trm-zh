##### ​F5.1.225 STM, STMIA, STMEA

##### F5.1.225 STM, STMIA, STMEA

Store Multiple (Increment After, Empty Ascending) stores multiple registers to consecutive memory locations using an address from a base register. The consecutive memory locations start at this address, and the address just above the last of those locations can optionally be written back to the base register.

The lowest-numbered register is loaded from the lowest memory address, through to the highest-numbered register from the highest memory address. See also <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg">Encoding of lists of general-purpose registers and the PC</a>.

Armv8.2 permits the deprecation of some Store Multiple ordering behaviors in AArch32 state. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc">FEAT_LSMAOC</a>. For details of related system instructions, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-226-STM--User-registers-?lang=en#isa_stm_u" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-226-STM--User-registers-?lang=en#isa_stm_u">STM (User registers)</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afad?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afad" />

</div>

###### Encoding

<div>

    STM{IA}{<c>}{<q>}  <Rn>{!}, <registers> // (Preferred syntax)

</div>

<div>

    STMEA{<c>}{<q>}  <Rn>{!}, <registers> // (Alternate syntax, Empty Ascending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(16) = register_list;
    let wback : boolean = (W == ‘1’);
    if n == 15 || BitCount(registers) < 1 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `BitCount(registers) < 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as an `STM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15. If the instruction specifies writeback, the modification to the base address on writeback might differ from the number of registers stored.

If `n == 15 && wback`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction executes with writeback to the PC. The instruction is handled as described in Using R15.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aba0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aba0" />

</div>

###### Encoding

<div>

    STM{IA}{<c>}{<q>}  <Rn>!, <registers> // (Preferred syntax)

</div>

<div>

    STMEA{<c>}{<q>}  <Rn>!, <registers> // (Alternate syntax, Empty Ascending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(16) = ‘00000000’::register_list;
    let wback : boolean = TRUE;
    if BitCount(registers) < 1 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `BitCount(registers) < 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as an `STM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15. If the instruction specifies writeback, the modification to the base address on writeback might differ from the number of registers stored.

If `n == 15 && wback`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction executes with writeback to the PC. The instruction is handled as described in Using R15.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0a2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0a2" />

</div>

###### Encoding

<div>

    STM{IA}{<c>}.W  <Rn>{!}, <registers> // (Preferred syntax, if <Rn>, '!' and <registers> can be represented in T1)

</div>

<div>

    STMEA{<c>}.W  <Rn>{!}, <registers> // (Alternate syntax, Empty Ascending stack, if <Rn>, '!' and <registers> can be represented in T1)

</div>

<div>

    STM{IA}{<c>}{<q>}  <Rn>{!}, <registers> // (Preferred syntax)

</div>

<div>

    STMEA{<c>}{<q>}  <Rn>{!}, <registers> // (Alternate syntax, Empty Ascending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(16) = P::M::register_list;
    let wback : boolean = (W == ‘1’);
    if n == 15 || BitCount(registers) < 2 then UnpredictableProcedure(); end;
    if wback && registers[n] == ‘1’ then UnpredictableProcedure(); end;
    if registers[13] == ‘1’ then UnpredictableProcedure(); end;
    if registers[15] == ‘1’ then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `BitCount(registers) < 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as an `STM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15. If the instruction specifies writeback, the modification to the base address on writeback might differ from the number of registers stored.

If `BitCount(registers) == 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as described, with no change to its behavior and no additional side effects.

- The instruction operates as an `STM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15.

If `wback && registers<n> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction executes but the value stored for the base register is <span class="small">UNKNOWN</span>.

If `registers<13> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs all of the stores using the specified addressing mode but the value of R13 is <span class="small">UNKNOWN</span>.

If `registers<15> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The store instruction performs all of the stores using the specified addressing mode but the value of R15 is <span class="small">UNKNOWN</span>.

If `n == 15 && wback`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes without writeback of the base address.

- The instruction executes with writeback to the PC. The instruction is handled as described in Using R15.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

IA  
<a href="" id="isa_stm_ia__2">​</a>

Is an optional suffix for the Increment After form.

<!-- -->

\<c\>  
<a href="" id="isa_stm_c__5">​</a> <a href="" id="isa_stm_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_stm_qw_option">​</a> <a href="" id="isa_stm_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_stm_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

!  
<a href="" id="isa_stm_bang_choice">​</a>

The address adjusted by the size of the data loaded is written back to the base register. If specified, it is encoded in the “W” field as 1, otherwise this field defaults to 0.

<!-- -->

\<registers\>  
<a href="" id="isa_stm_registers__3">​</a>

For the “A1” variants: is a list of one or more registers to be stored, separated by commas and surrounded by { and }.

The PC can be in the list. However, Arm deprecates the use of instructions that include the PC in the list.

If base register writeback is specified, and the base register is not the lowest-numbered register in the list, such an instruction stores an <span class="small">UNKNOWN</span> value for the base register.

<a href="" id="isa_stm_registers__28">​</a>

For the “T1” variants: is a list of one or more registers to be stored, separated by commas and surrounded by { and }. The registers in the list must be in the range R0-R7, encoded in the “register_list” field. If the base register is not the lowest-numbered register in the list, such an instruction stores an <span class="small">UNKNOWN</span> value for the base register.

<a href="" id="isa_stm_registers__30">​</a>

For the “T2” variants: is a list of one or more registers to be stored, separated by commas and surrounded by { and }.

The registers in the list must be in the range R0-R12, encoded in the “register_list” field, and can optionally contain the LR. If the LR is in the list, the “M” field is set to 1, otherwise it defaults to 0.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        var address : bits(32) = R(n);
        for i = 0 to 14 do
            if registers[i] == ‘1’ then
                if i == n && wback && i != LowestSetBit(registers) then
                    MemS{32}(address) = ARBITRARY : bits(32);  // Only possible for encodings T1 and A1
                else
                    MemS{32}(address) = R(i);
                end;
                address = address + 4;
            end;
        end;
        if registers[15] == ‘1’ then  // Only possible for encoding A1
            MemS{32}(address) = PCStoreValue();
        end;
        if wback then R(n) = R(n) + 4*BitCount(registers); end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
