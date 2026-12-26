##### ​F5.1.71 LDMDB, LDMEA

##### F5.1.71 LDMDB, LDMEA

Load Multiple Decrement Before (Empty Ascending) loads multiple registers from consecutive memory locations using an address from a base register. The consecutive memory locations end just below this address, and the address of the lowest of those locations can optionally be written back to the base register.

The lowest-numbered register is loaded from the lowest memory address, through to the highest-numbered register from the highest memory address. See also <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg">Encoding of lists of general-purpose registers and the PC</a>.

Armv8.2 permits the deprecation of some Load Multiple ordering behaviors in AArch32 state. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc">FEAT_LSMAOC</a>. The registers loaded can include the PC, causing a branch to a loaded address. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>. Related system instructions are <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-69-LDM--User-registers-?lang=en#isa_ldm_u" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-69-LDM--User-registers-?lang=en#isa_ldm_u">LDM (User registers)</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-68-LDM--exception-return-?lang=en#isa_ldm_e" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-68-LDM--exception-return-?lang=en#isa_ldm_e">LDM (exception return)</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-71-LDMDB--LDMEA?lang=en#isa_ldmdb_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-71-LDMDB--LDMEA?lang=en#isa_ldmdb_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-71-LDMDB--LDMEA?lang=en#isa_ldmdb_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-71-LDMDB--LDMEA?lang=en#isa_ldmdb_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a572?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a572" />

</div>

###### Encoding

<div>

    LDMDB{<c>}{<q>}  <Rn>{!}, <registers> // (Preferred syntax)

</div>

<div>

    LDMEA{<c>}{<q>}  <Rn>{!}, <registers> // (Alternate syntax, Empty Ascending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(16) = register_list;
    let wback : boolean = (W == ‘1’);
    if n == 15 || BitCount(registers) < 1 then UnpredictableProcedure(); end;
    if wback && registers[n] == ‘1’ then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && registers<n> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode and the content of the register that is written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during such an instruction, the base address might be corrupted so that the instruction cannot be repeated.

If `BitCount(registers) < 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as `LDM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15. If the instruction specifies writeback, the modification to the base address on writeback might differ from the number of registers loaded.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac9c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac9c" />

</div>

###### Encoding

<div>

    LDMDB{<c>}{<q>}  <Rn>{!}, <registers> // (Preferred syntax)

</div>

<div>

    LDMEA{<c>}{<q>}  <Rn>{!}, <registers> // (Alternate syntax, Empty Ascending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(16) = P::M::register_list;
    let wback : boolean = (W == ‘1’);
    if n == 15 || BitCount(registers) < 2 || (P == ‘1’ && M == ‘1’) then UnpredictableProcedure(); end;
    if wback && registers[n] == ‘1’ then UnpredictableProcedure(); end;
    if registers[13] == ‘1’ then UnpredictableProcedure(); end;
    if registers[15] == ‘1’ && InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `wback && registers<n> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode and the content of the register that is written back is <span class="small">UNKNOWN</span>. In addition, if an exception occurs during such an instruction, the base address might be corrupted so that the instruction cannot be repeated.

If `BitCount(registers) < 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes as `LDM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15. If the instruction specifies writeback, the modification to the base address on writeback might differ from the number of registers loaded.

If `BitCount(registers) == 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction loads a single register using the specified addressing modes.

- The instruction executes as `LDM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15.

If `registers<13> == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction performs all of the loads using the specified addressing mode, but R13 is <span class="small">UNKNOWN</span>.

If `P == '1' && M == '1'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction loads the register list and either R14 or R15, both R14 and R15, or neither of these registers.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_ldmdb_c__5">​</a> <a href="" id="isa_ldmdb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_ldmdb_qw_option">​</a> <a href="" id="isa_ldmdb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_ldmdb_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

!  
<a href="" id="isa_ldmdb_bang_choice">​</a>

The address adjusted by the size of the data loaded is written back to the base register. If specified, it is encoded in the “W” field as 1, otherwise this field defaults to 0.

<!-- -->

\<registers\>  
<a href="" id="isa_ldmdb_registers__4">​</a>

For the “A1” variants: is a list of one or more registers to be loaded, separated by commas and surrounded by { and }.

The PC can be in the list.

Arm deprecates using these instructions with both the LR and the PC in the list.

<a href="" id="isa_ldmdb_registers__31">​</a>

For the “T1” variants: is a list of one or more registers to be loaded, separated by commas and surrounded by { and }. The registers in the list must be in the range R0-R12, encoded in the “register_list” field, and can optionally contain one of the LR or the PC. If the LR is in the list, the “M” field is set to 1, otherwise it defaults to 0. If the PC is in the list, the “P” field is set to 1, otherwise it defaults to 0.

If the PC is in the list:

- The LR must not be in the list.
- The instruction must be either outside any IT block, or the last instruction in an IT block.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        var address : bits(32) = R(n) - 4*BitCount(registers);
        var data : bits(32);
        for i = 0 to 14 do
            if registers[i] == ‘1’ then
                if i != n then
                    R(i) = MemS{32}(address);
                else
                    data = MemS{32}(address);
                end;
                address = address + 4;
            end;
        end;
        if registers[15] == ‘1’ then
            LoadWritePC(MemS{32}(address));
        end;
        if wback && registers[n] == ‘1’ then
            R(n) = ARBITRARY : bits(32);
        end;
        if wback && registers[n] == ‘0’ then
            R(n) = R(n) - 4*BitCount(registers);
        end;
        if !wback && registers[n] == ‘1’ then
            R(n) = data;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
