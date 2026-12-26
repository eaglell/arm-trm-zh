##### ​F5.1.226 STM (User registers)

##### F5.1.226 STM (User registers)

Store Multiple (User registers)

In an EL1 mode other than System mode, Store Multiple (User registers) stores multiple User mode registers to consecutive memory locations using an address from a base register. The PE reads the base register value normally, using the current mode to determine the correct Banked version of the register. This instruction cannot writeback to the base register.

Store Multiple (User registers) is <span class="small">UNDEFINED</span> in Hyp mode, and <span class="small">CONSTRAINED UNPREDICTABLE</span> in User or System modes.

Armv8.2 permits the deprecation of some Store Multiple ordering behaviors in AArch32 state. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc">FEAT_LSMAOC</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aeec?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aeec" />

</div>

###### Encoding

<div>

    STM{<amode>}{<c>}{<q>}  <Rn>, <registers>^

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let registers : bits(16) = register_list;
    let increment : boolean = (U == ‘1’);
    let wordhigher : boolean = (P == U);
    if n == 15 || BitCount(registers) < 1 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `BitCount(registers) < 1`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as an `STM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<amode\>  
<a href="" id="isa_stm_u_amode">​</a>

is one of:

DA  
Decrement After. The consecutive memory addresses end at the address in the base register. Encoded as P = 0, U = 0.

ED  
Empty Descending. For this instruction, a synonym for `DA`.

DB  
Decrement Before. The consecutive memory addresses end one word below the address in the base register. Encoded as P = 1, U = 0.

FD  
Full Descending. For this instruction, a synonym for `DB`.

IA  
Increment After. The consecutive memory addresses start at the address in the base register. This is the default. Encoded as P = 0, U = 1.

EA  
Empty Ascending. For this instruction, a synonym for `IA`.

IB  
Increment Before. The consecutive memory addresses start one word above the address in the base register. Encoded as P = 1, U = 1.

FA  
Full Ascending. For this instruction, a synonym for `IB`.

<!-- -->

\<c\>  
<a href="" id="isa_stm_u_c__5">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_stm_u_qw_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_stm_u_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<registers\>  
<a href="" id="isa_stm_u_registers__6">​</a>

Is a list of one or more registers, separated by commas and surrounded by { and }. It specifies the set of registers to be stored by the `STM` instruction. The registers are stored with the lowest-numbered register to the lowest memory address, through to the highest-numbered register to the highest memory address. See also <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-6-Encoding-of-lists-of-general-purpose-registers-and-the-PC?lang=en#chddbedg">Encoding of lists of general-purpose registers and the PC</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if PSTATE.EL == EL2 then
            Undefined();
        elsif PSTATE.M IN {M32_User,M32_System} then
            UnpredictableProcedure();
        else
            let length : integer = 4*BitCount(registers);
            var address : bits(32) = if increment then R(n) else R(n)-length;
            if wordhigher then address = address+4; end;
            for i = 0 to 14 do
                if registers[i] == ‘1’ then  // Store User mode register
                    MemS{32}(address) = Rmode(i, M32_User);
                    address = address + 4;
                end;
            end;
            if registers[15] == ‘1’ then
                MemS{32}(address) = PCStoreValue();
            end;
        end;
    end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `PSTATE.M IN {M32_User,M32_System}`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction operates as an `STM` with the same addressing mode but targeting an unspecified set of registers. These registers might include R15.

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
